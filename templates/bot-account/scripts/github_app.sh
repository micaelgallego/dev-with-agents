#!/usr/bin/env bash
# The session of the agent in GitHub, with a GitHub App:
#
#   export GH_TOKEN=$(scripts/github_app.sh token __OWNER__/__PROJECT__)
#   scripts/github_app.sh git-credential __OWNER__/__PROJECT__ get      # git calls it: see `setup`
#   scripts/github_app.sh setup __OWNER__/__PROJECT__                   # only once in each clone
#
# In ~/.config/github-app, outside the repository: `key.pem`, the private key, and `id`, the App ID.
set -euo pipefail
umask 077
directory=${GITHUB_APP_DIR:-$HOME/.config/github-app}
repository=${2:-}
[[ "$repository" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]] || { sed -n '2,8s/^# \{0,1\}//p' "$0" >&2; exit 2; }

base64url() { openssl base64 -A | tr '+/' '-_' | tr -d '='; }

# Signed with the key, it says for some minutes that we are the App.
signed() {
  local now text
  now=$(date +%s)
  text=$(printf '{"alg":"RS256","typ":"JWT"}' | base64url).$(
    printf '{"iat":%d,"exp":%d,"iss":"%s"}' $((now - 60)) $((now + 540)) "$(tr -d '[:space:]' < "$directory/id")" | base64url)
  printf '%s.%s' "$text" "$(printf %s "$text" | openssl dgst -sha256 -sign "$directory/key.pem" | base64url)"
}

# The header does not go in the arguments, that any process of the machine can see.
api() {
  curl --silent --show-error --fail-with-body --header "Accept: application/vnd.github+json" \
    --config <(printf 'header = "Authorization: Bearer %s"\n' "$(signed)") "https://api.github.com/$1" "${@:2}"
}

# Only for this repository. It lasts an hour, and is kept 50 minutes to ask for few.
token() {
  local kept=$directory/token-${repository/\//--} installation
  if [ -z "$(find "$kept" -mmin -50 -size +0 2> /dev/null)" ]; then
    installation=$(api "repos/$repository/installation" | jq --exit-status .id)
    api "app/installations/$installation/access_tokens" --data "{\"repositories\": [\"${repository#*/}\"]}" \
      | jq --exit-status --raw-output .token > "$kept.new"
    mv "$kept.new" "$kept"
  fi
  cat "$kept"
}

case "$1" in
  token) token ;;
  git-credential)
    [ "${3:-}" = get ] || exit 0
    printf 'username=x-access-token\npassword=%s\n' "$(token)"
    ;;
  setup)
    slug=$(api app | jq --exit-status --raw-output .slug)
    id=$(curl --silent --show-error --fail "https://api.github.com/users/$slug%5Bbot%5D" | jq --exit-status .id)
    git config --local user.name "${slug}[bot]"
    git config --local user.email "$id+${slug}[bot]@users.noreply.github.com"
    # The empty one forgets the credentials of the machine, which can be of a person.
    git config --local --replace-all credential.https://github.com.helper ""
    git config --local --add credential.https://github.com.helper "!'$(realpath "$0")' git-credential $repository"
    echo "The commits of this clone are of ${slug}[bot]."
    ;;
  *) echo "Unknown: $1" >&2; exit 2 ;;
esac

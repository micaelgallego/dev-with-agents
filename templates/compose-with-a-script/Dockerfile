# ADAPT: this is only the part that puts the Compose file inside the image, with its version. The CD gives RELEASE.
ARG RELEASE=edge
COPY compose.release.yaml /release/compose.yaml
RUN sed -i "s|__IMAGE__:edge|__IMAGE__:$RELEASE|" /release/compose.yaml

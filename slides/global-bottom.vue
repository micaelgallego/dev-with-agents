<template>
  <div v-if="$nav.currentPage > 1" class="absolute bottom-4 right-8 text-base opacity-60">
    {{ $nav.currentPage }} / {{ $nav.total }}
  </div>
</template>

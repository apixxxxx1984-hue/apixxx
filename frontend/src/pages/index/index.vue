<template>
  <view class="container">
    <ad-generator />
  </view>
</template>

<script>
import AdGenerator from '@/components/AdGenerator.vue'

export default {
  components: { AdGenerator }
}
</script>

<style scoped>
.container { padding: 16px }
</style>
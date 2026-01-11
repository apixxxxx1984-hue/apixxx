<template>
  <view class="card">
    <view class="field">
      <text>商品名称</text>
      <input v-model="product_name" placeholder="例如：时尚运动鞋" />
    </view>

    <view class="field">
      <text>分类</text>
      <input v-model="category" placeholder="例如：鞋子" />
    </view>

    <view class="field">
      <text>卖点（逗号分隔）</text>
      <input v-model="selling_points_raw" placeholder="例如：轻量,防滑" />
    </view>

    <view class="field">
      <text>图片 URL（可选）</text>
      <input v-model="image_url" placeholder="http://..." />
    </view>

    <view class="field">
      <text>风格</text>
      <radio-group v-model="style">
        <label><radio value="professional"/> 专业风</label>
        <label style="margin-left: 12px;"><radio value="promotional"/> 促销风</label>
      </radio-group>
    </view>

    <view class="actions">
      <button @click="generate" :loading="loading">生成广告</button>
    </view>

    <view class="preview" v-if="result">
      <text class="section-title">预览</text>
      <view class="banner" :style="bannerStyle">
        <image v-if="image_url" :src="image_url" mode="aspectFill" />
        <view class="taglines">
          <view v-for="(t, i) in result.taglines" :key="i" class="tagline">{{ t }}</view>
        </view>
      </view>

      <view class="section">
        <text class="section-title">设计建议（JSON）</text>
        <textarea :value="JSON.stringify(result.design_suggestions, null, 2)" readonly></textarea>
      </view>
    </view>

  </view>
</template>

<script>
import { generateAd } from '@/services/api'
export default {
  data() {
    return {
      product_name: '',
      category: '',
      selling_points_raw: '',
      image_url: '',
      style: 'professional',
      loading: false,
      result: null,
    }
  },
  computed: {
    selling_points() {
      return this.selling_points_raw ? this.selling_points_raw.split(',').map(s => s.trim()) : []
    },
    bannerStyle() {
      const colors = this.result?.design_suggestions?.background_colors || ['#fff']
      return { backgroundColor: colors[0], padding: '12px' }
    }
  },
  methods: {
    async generate() {
      this.loading = true
      try {
        const payload = {
          product_name: this.product_name,
          category: this.category,
          selling_points: this.selling_points,
          image_url: this.image_url,
          style: this.style
        }
        const res = await generateAd(payload)
        if (res.success) {
          this.result = res.data
        } else {
          uni.showToast({ title: '生成失败', icon: 'none' })
        }
      } catch (e) {
        uni.showToast({ title: '请求出错', icon: 'none' })
        console.error(e)
      } finally {
        this.loading = false
      }
    }
  }
}
</script>

<style scoped>
.card { background: #fff; padding: 16px; border-radius: 6px }
.field { margin-bottom: 12px }
.actions { margin-top: 8px }
.preview { margin-top: 16px }
.banner { height: 160px; display: flex; align-items: center; justify-content: center }
.taglines { display: flex; flex-direction: column }
.tagline { font-weight: bold; margin: 4px 0 }
.section { margin-top: 12px }
.section-title { font-weight: 600 }
</style>
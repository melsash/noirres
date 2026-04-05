import { defineStore } from 'pinia'

export const useAdsStore = defineStore('ads', () => {
  const config = useRuntimeConfig()
  const BASE = config.public.apiBase

  const ads = ref([])
  const stats = ref({ total: 0, by_status: [], by_bank: [] })
  const loading = ref(false)

  const filters = ref({
    bank: '',
    status: '',
    date_from: '',
    date_to: '',
    keyword: '',
  })

  async function fetchAds() {
    loading.value = true
    const params = new URLSearchParams()
    Object.entries(filters.value).forEach(([k, v]) => { if (v) params.set(k, v) })
    const data = await $fetch(`${BASE}/api/ads/?${params}`)
    ads.value = data
    loading.value = false
  }

  async function fetchStats() {
    stats.value = await $fetch(`${BASE}/api/stats/`)
  }

  function getExportUrl() {
    const params = new URLSearchParams()
    Object.entries(filters.value).forEach(([k, v]) => { if (v) params.set(k, v) })
    return `${BASE}/api/export/?${params}`
  }

  return { ads, stats, filters, loading, fetchAds, fetchStats, getExportUrl }
})
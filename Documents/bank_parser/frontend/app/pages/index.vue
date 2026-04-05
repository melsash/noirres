<template>
  <div class="container">
    <h1>🏦 Bank Ads Monitor</h1>
    <div v-if="parseMsg" class="parse-msg" :class="parseMsg.type">
      {{ parseMsg.text }}
    </div>

    <!-- Stats -->
    <div class="stats-row" v-if="store.stats.total">
      <div class="stat-card" v-for="s in store.stats.by_status" :key="s.status">
        <div class="stat-num">{{ s.count }}</div>
        <div class="stat-label" :class="s.status.toLowerCase()">{{ s.status }}</div>
      </div>
      <div class="stat-card">
        <div class="stat-num">{{ store.stats.total }}</div>
        <div class="stat-label">ВСЕГО</div>
      </div>
    </div>

    <!-- Filters -->
    <div class="filters">
      <select v-model="store.filters.bank" @change="store.fetchAds()">
        <option value="">Все банки</option>
        <option value="kaspi">Kaspi</option>
        <option value="halyk">Halyk</option>
      </select>

      <select v-model="store.filters.status" @change="store.fetchAds()">
        <option value="">Все статусы</option>
        <option value="NEW">NEW</option>
        <option value="UPDATED">UPDATED</option>
        <option value="DELETED">DELETED</option>
      </select>

      <input v-model="store.filters.date_from" type="date" @change="store.fetchAds()" placeholder="Дата от" />
      <input v-model="store.filters.date_to" type="date" @change="store.fetchAds()" placeholder="Дата до" />
      <input v-model="store.filters.keyword" type="text" @input="store.fetchAds()" placeholder="Ключевое слово..." />

      <a :href="store.getExportUrl()" class="export-btn"> Excel</a>
      <button @click="runParser" :disabled="parsing" class="parse-btn">
        {{ parsing ? '⏳ Парсинг...' : '▶ Запустить парсинг' }}
      </button>
    </div>

    <!-- Table -->
    <div v-if="store.loading" class="loading">Загрузка...</div>
    <table v-else>
      <thead>
        <tr>
          <th>Банк</th>
          <th>Текст</th>
          <th>Статус</th>
          <th>Дата</th>
          <th>Ссылка</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="ad in store.ads" :key="ad.id" :class="ad.status.toLowerCase()">
          <td><b>{{ ad.bank }}</b></td>
          <td>{{ ad.text }}</td>
          <td><span class="badge" :class="ad.status.toLowerCase()">{{ ad.status }}</span></td>
          <td>{{ ad.created_at }}</td>
          <td><a :href="ad.url" target="_blank">🔗</a></td>
        </tr>
      </tbody>
    </table>

    <div v-if="!store.loading && !store.ads.length" class="empty">Ничего не найдено</div>
  </div>
</template>

<script setup>
import { useAdsStore } from '~/stores/ads'
const store = useAdsStore()

const parsing = ref(false)
const parseMsg = ref(null)

async function runParser() {
  parsing.value = true
  parseMsg.value = null
  try {
    await $fetch('http://127.0.0.1:8000/api/parse/', { method: 'POST' })
    parseMsg.value = { text: 'Парсинг запущен! Данные обновятся через ~30 секунд', type: 'success' }
    setTimeout(() => { store.fetchAds(); store.fetchStats() }, 15000)
    setTimeout(() => { parseMsg.value = null }, 5000)
  } catch(e) {
    parseMsg.value = { text: 'Ошибка запуска парсинга', type: 'error' }
  } finally {
    parsing.value = false
  }
}

onMounted(() => { store.fetchAds(); store.fetchStats() })
</script>

<style>
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: sans-serif; background: #f5f5f5; color: #333; }
.container { max-width: 1200px; margin: 0 auto; padding: 24px; }
h1 { margin-bottom: 24px; font-size: 28px; }

.stats-row { display: flex; gap: 12px; margin-bottom: 24px; flex-wrap: wrap; }
.stat-card { background: white; border-radius: 10px; padding: 16px 24px; text-align: center; box-shadow: 0 2px 8px rgba(0,0,0,0.08); min-width: 100px; }
.stat-num { font-size: 32px; font-weight: bold; }
.stat-label { font-size: 12px; font-weight: 600; margin-top: 4px; }
.stat-label.new { color: #16a34a; }
.stat-label.updated { color: #d97706; }
.stat-label.deleted { color: #dc2626; }

.filters { display: flex; gap: 10px; margin-bottom: 20px; flex-wrap: wrap; align-items: center; }
.filters select, .filters input { padding: 8px 12px; border: 1px solid #ddd; border-radius: 6px; font-size: 14px; }
.export-btn { background: #16a34a; color: white; padding: 8px 16px; border-radius: 6px; text-decoration: none; font-size: 14px; }

table { width: 100%; background: white; border-radius: 10px; overflow: hidden; box-shadow: 0 2px 8px rgba(0,0,0,0.08); border-collapse: collapse; }
thead { background: #1e3a5f; color: white; }
th { padding: 14px 16px; text-align: left; font-size: 13px; }
td { padding: 12px 16px; border-bottom: 1px solid #f0f0f0; font-size: 14px; }
tr:last-child td { border-bottom: none; }
tr.deleted td { opacity: 0.5; }
tr:hover td { background: #f9f9f9; }

.badge { padding: 3px 10px; border-radius: 20px; font-size: 12px; font-weight: 600; }
.badge.new { background: #dcfce7; color: #16a34a; }
.badge.updated { background: #fef3c7; color: #d97706; }
.badge.deleted { background: #fee2e2; color: #dc2626; }

.loading, .empty { text-align: center; padding: 40px; color: #999; }
.parse-btn { background: #2563eb; color: white; padding: 8px 16px; border-radius: 6px; border: none; cursor: pointer; font-size: 14px; }
.parse-btn:disabled { opacity: 0.6; cursor: not-allowed; }
.parse-msg { padding: 12px 16px; border-radius: 8px; margin-bottom: 16px; font-weight: 500; }
.parse-msg.success { background: #dcfce7; color: #16a34a; }
.parse-msg.error { background: #fee2e2; color: #dc2626; }
</style>
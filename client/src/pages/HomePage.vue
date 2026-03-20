<script setup>
import { onMounted } from "vue";
import { useRouter } from "vue-router";
import { useAuth } from "../services/auth";

const router = useRouter();
const {
  API_BASE_URL,
  currentUser,
  loading,
  error,
  message,
  fetchProfile,
  refreshSession,
  logoutUser,
} = useAuth();

async function refreshAndReload() {
  const ok = await refreshSession();
  if (ok) await fetchProfile();
}

async function logout() {
  await logoutUser();
  router.push({ name: "login" });
}

onMounted(() => {
  if (!currentUser.value) fetchProfile();
});
</script>

<template>
  <section class="space-y-4 rounded border border-slate-700 p-5">
    <h1 class="text-2xl font-bold">Home</h1>
    <p class="text-slate-300">Connected to {{ API_BASE_URL }}</p>

    <div v-if="message" class="rounded bg-emerald-900/40 border border-emerald-500 p-3">{{ message }}</div>
    <div v-if="error" class="rounded bg-rose-900/40 border border-rose-500 p-3">{{ error }}</div>

    <div class="flex flex-wrap gap-2">
      <button class="rounded bg-sky-700 px-4 py-2 hover:bg-sky-600" :disabled="loading" @click="fetchProfile">Fetch Profile</button>
      <button class="rounded bg-amber-700 px-4 py-2 hover:bg-amber-600" :disabled="loading" @click="refreshAndReload">Refresh Token</button>
      <button class="rounded bg-rose-700 px-4 py-2 hover:bg-rose-600" :disabled="loading" @click="logout">Logout</button>
    </div>

    <pre v-if="currentUser" class="overflow-auto rounded bg-slate-900 border border-slate-700 p-3 text-sm">{{ JSON.stringify(currentUser, null, 2) }}</pre>
  </section>
</template>

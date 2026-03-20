<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import { useAuth } from "../services/auth";

const router = useRouter();
const { loginUser, fetchProfile, loading, error, message, clearFeedback } = useAuth();

const form = ref({
  username: "",
  password: "",
});

async function submit() {
  const ok = await loginUser(form.value);
  if (!ok) return;
  await fetchProfile();
  router.push({ name: "home" });
}
</script>

<template>
  <section class="space-y-4 rounded border border-slate-700 p-5">
    <h1 class="text-2xl font-bold">Login</h1>

    <div v-if="message" class="rounded bg-emerald-900/40 border border-emerald-500 p-3">{{ message }}</div>
    <div v-if="error" class="rounded bg-rose-900/40 border border-rose-500 p-3">{{ error }}</div>

    <form class="space-y-3" @submit.prevent="submit">
      <input v-model="form.username" class="w-full rounded bg-slate-900 border border-slate-700 p-2" placeholder="Username or email" required @focus="clearFeedback" />
      <input v-model="form.password" type="password" class="w-full rounded bg-slate-900 border border-slate-700 p-2" placeholder="Password" required @focus="clearFeedback" />
      <button class="rounded bg-emerald-600 px-4 py-2 font-medium hover:bg-emerald-500" :disabled="loading">Sign in</button>
    </form>
  </section>
</template>

<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import { useAuth } from "../services/auth";

const router = useRouter();
const { registerUser, loading, error, message, clearFeedback } = useAuth();

const form = ref({
  username: "",
  email: "",
  full_name: "",
  password: "",
});

async function submit() {
  const ok = await registerUser(form.value);
  if (!ok) return;
  form.value = { username: "", email: "", full_name: "", password: "" };
  setTimeout(() => router.push({ name: "login" }), 600);
}
</script>

<template>
  <section class="space-y-4 rounded border border-slate-700 p-5">
    <h1 class="text-2xl font-bold">Register</h1>

    <div v-if="message" class="rounded bg-emerald-900/40 border border-emerald-500 p-3">{{ message }}</div>
    <div v-if="error" class="rounded bg-rose-900/40 border border-rose-500 p-3">{{ error }}</div>

    <form class="space-y-3" @submit.prevent="submit">
      <input v-model="form.username" class="w-full rounded bg-slate-900 border border-slate-700 p-2" placeholder="Username" required @focus="clearFeedback" />
      <input v-model="form.email" type="email" class="w-full rounded bg-slate-900 border border-slate-700 p-2" placeholder="Email" required @focus="clearFeedback" />
      <input v-model="form.full_name" class="w-full rounded bg-slate-900 border border-slate-700 p-2" placeholder="Full name" required @focus="clearFeedback" />
      <input v-model="form.password" type="password" class="w-full rounded bg-slate-900 border border-slate-700 p-2" placeholder="Password" required @focus="clearFeedback" />
      <button class="rounded bg-indigo-600 px-4 py-2 font-medium hover:bg-indigo-500" :disabled="loading">Create account</button>
    </form>
  </section>
</template>

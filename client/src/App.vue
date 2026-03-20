<template>
  <main class="min-h-screen bg-slate-950 text-slate-100 p-6">
    <div class="mx-auto max-w-3xl space-y-6">
      <header class="flex items-center justify-between">
        <h1 class="text-3xl font-bold">Auth Demo Client</h1>
        <nav class="flex gap-2">
          <RouterLink to="/register" class="rounded border border-slate-700 px-3 py-1 hover:bg-slate-800">Register</RouterLink>
          <RouterLink to="/login" class="rounded border border-slate-700 px-3 py-1 hover:bg-slate-800">Login</RouterLink>
          <RouterLink to="/" class="rounded border border-slate-700 px-3 py-1 hover:bg-slate-800">Home</RouterLink>
        </nav>
      </header>
      <RouterView />
    </div>
  </main>
</template>

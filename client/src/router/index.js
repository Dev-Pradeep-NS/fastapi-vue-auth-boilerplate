import { createRouter, createWebHistory } from "vue-router";

import HomePage from "../pages/HomePage.vue";
import LoginPage from "../pages/LoginPage.vue";
import RegisterPage from "../pages/RegisterPage.vue";
import { useAuth } from "../services/auth";

const routes = [
  { path: "/", name: "home", component: HomePage, meta: { requiresAuth: true } },
  { path: "/login", name: "login", component: LoginPage },
  { path: "/register", name: "register", component: RegisterPage },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

router.beforeEach((to) => {
  const { isLoggedIn } = useAuth();
  if (to.meta.requiresAuth && !isLoggedIn.value) return { name: "login" };
  if ((to.name === "login" || to.name === "register") && isLoggedIn.value) {
    return { name: "home" };
  }
  return true;
});

export default router;

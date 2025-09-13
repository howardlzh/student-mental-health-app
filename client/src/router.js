import { createRouter, createWebHistory } from 'vue-router';
import BreathingExercise from './components/BreathingExercise.vue';

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/breathing',
      component: BreathingExercise
    }
  ]
});

export default router;
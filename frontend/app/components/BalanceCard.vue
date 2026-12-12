<script setup lang="ts">
defineProps<{ balance: number }>()
</script>


<template>

    <div class=" rounded-2xl bg-emerald-600 p-6 text-white shadow">
        <p class=" text-sm opacity-80">Current balance</p>
        <p class="mt-2 text-4xl font-bold">${{ balance.toFixed(2) }} - US dollars</p>
    </div>
</template>
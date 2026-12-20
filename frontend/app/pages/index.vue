<script setup lang="ts">
const { balance, history, count, error, load, send } = useBank()


// Load data when the page opens in the browser
onMounted(load)
</script>




<template>
    <main class="min-h-screen bg-gray-100 py-10">
        <div class="mx-auto  max-w-xl space-y-6 px-4">
            <h1 class="text-2xl font-bold">SmallBanking</h1>
            <BalanceCard :balance="balance" />
            <p v-if="error" class=" rounded-lg  bg-rose-50 px-4 py-3  text-sm text-rose-700">
                {{ error }}
            </p>
            <TransactionForm @submit="send" />
            <HistoryTable :items="history" , :count="count" />
        </div>
    </main>
</template>
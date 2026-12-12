<script setup lang="ts">

const emit = defineEmits<{
    submit: [type: 'deposit' | 'withdraw', amount: number]
}>()

const amount = ref<number | null>(null)

function handle(type: 'deposit' | 'withdraw') {
    if (!amount.value || amount.value <= 0) return
    emit('submit', type, amount.value)
    amount.value = null
}
</script>



<template>
    <div class=" rounded-2xl bg-white p-6 shadow">
        <label class="text-sm text-gray-600">Amount</label>
        <input v-model.number="amount" type="number" min="0.01" step="0.01" placeholder="0.00"
            class="mt-2 w-full rounded-lg border border-gray-300 px-3 py-2 outline-none focus:border-emerald-500" />
        <div class="mt-2 grid grid-cols-2 gap-3">
            <button class="cursor-pointer rounded-lg bg-emerald-600 py-2 font-medium text-white hover:bg-emerald-700"
                @click="handle('deposit')">
                Deposit
            </button>
            <button class="cursor-pointer rounded-lg bg-rose-600 py-2 font-medium text-white hover:bg-rose-700"
                @click="handle('withdraw')">
                Withdraw
            </button>
        </div>
    </div>
</template>
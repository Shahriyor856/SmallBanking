<script setup lang="ts">
import type { Transaction } from '~/composables/useBank'

defineProps<{ items: Transaction[]; count: number }>()
</script>





<template>
    <div class="rounded-2xl bg-white p-6 shadow max-h-96 overflow-y-auto">
        <div class=" flex justify-between">
            <h2 class="mb-4 font-semibold">Transaction history</h2>
            <h2 class="mb-4 font-semibold">Total transactions: {{ count }}</h2>
        </div>
        <p v-if="!items.length" class=" text-sm text-gray-500">No transactions yet</p>

        <table v-else class=" w-full  text-sm">
            <thead>
                <tr class=" text-left text-gray-500">
                    <th class=" pb-2">#</th>
                    <th class=" pb-2">Type</th>
                    <th class=" pb-2  text-right">Amount</th>
                    <th class=" pb-2  text-right">Date</th>
                </tr>
            </thead>
            <tbody>
                <tr v-for="t in items" :key="t.id" class="border-t  border-gray-100">
                    <td class="py-2">{{ t.id }}</td>
                    <td class="py-2">{{ t.type }}</td>
                    <td class=" py-2 text-right font-medium"
                        :class="t.type === 'Deposit' ? 'text-emerald-600' : 'text-rose-600'">{{ t.type === 'Deposit' ?
                            '+' : '-' }}${{ t.amount.toFixed(2) }}</td>
                    <td class="py-2  text-right text-gray-500">{{ t.created_at }}</td>
                </tr>
            </tbody>
        </table>
    </div>
</template>
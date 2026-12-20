const API = "http://localhost:8000";

export interface Transaction {
  id: number;
  type: "Deposit" | "Withdraw";
  amount: number;
  created_at: string;
}

export function useBank() {
  // useSate = shared state, same value in every component that calls useBank()

  const balance = useState<number>("balance", () => 0);
  const history = useState<Transaction[]>("history", () => []);
  const count = useState<number>("count", () => 0);
  const error = useState<string | null>("error", () => null);

  async function load() {
    // Run both requests at the same time
    const [b, h, c] = await Promise.all([
      $fetch<{ balance: number }>(`${API}/balance`),
      $fetch<Transaction[]>(`${API}/history`),
      $fetch<{ count: number }>(`${API}/count`),
    ]);
    balance.value = b.balance;
    history.value = h;
    count.value = c.count;
  }

  async function send(type: "deposit" | "withdraw", amount: number) {
    error.value = null;

    try {
      await $fetch(`${API}/${type}`, { method: "POST", body: { amount } });
      await load(); // refresh balance + history
    } catch (e: any) {
      // FastAPI puts the error message in detail
      const detail = e.data?.detail;
      error.value =
        typeof detail === "string" ? detail : "Amount must be greater than 0.";
    }
  }

  return { balance, history, count, error, load, send };
}

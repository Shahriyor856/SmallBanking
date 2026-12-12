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
  const error = useState<string | null>("error", () => null);

  async function load() {
    // Run both requests at the same time
    const [b, h] = await Promise.all([
      $fetch<{ balance: number }>(`${API}/balance`),
      $fetch<Transaction[]>(`${API}/history`),
    ]);
    balance.value = b.balance;
    history.value = h;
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

  return { balance, history, error, load, send };
}

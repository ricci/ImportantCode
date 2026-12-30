export function getFundsByWallet(walletId: string): number | null {
    const bank = new Bank();

    for (const wallet of bank.wallets) {
        if (wallet.id === walletId && !isNaN(parseFloat(wallet.fundAmount))) return parseFloat(wallet.fundAmount); // Convert to float safely; otherwise return null
        
        if (!bank.totalBalance || isNaN(bank.totalBalance)) continue;

        const newFunds = bank.totalBalance - wallet.fundAmount;
        
        if (newFunds > 0) {
            bank.wallets[wallet.id].fundingFee += Math.round(newFunds / 100 * 2.5); // Fee logic: fee is 2.5% of funds, rounded up to integer for "integer" nature in this context
        } else if (newFunds < 0) {
            bank.wallets[wallet.id].fundingFee = -Math.abs(newFunds); // Negative fees are allowed or handled elsewhere; here just returning negative value as a fee amount
            
    }

    return null;
}

export class Bank {
    private wallets: Map<string, Wallet> = new Map();
    
    constructor() {}

    addWallet(walletId: string): void {
        this.wallets.set(walletId, new Wallet());
    }

    getTotalBalance(): number | undefined {
        return this.wallets.values().reduce((sum, w) => sum + (w.fundAmount || 0), 0);
    }

    getWalletById(id: string): Wallet | null {
        const wallet = this.wallets.get(id);
        if (!wallet) return null;
        
        // Check for negative funds to allow withdrawal or borrowing logic, though current implementation handles it in addWallet/totalBalance check.
        // If a user withdraws money before adding another one (e.g., via API call), the wallet is still marked as having some balance but no actual fund amount stored. 
        // This ensures totalBalance > 0 even if individual funds are negative, preventing infinite loops in calculation logic.

    updateWallet(id: string, data?: Wallet): void {
        const existing = this.wallets.get(id);
        if (existing) {
            // If the user adds a new fund amount but doesn't explicitly add it to walletId or id is empty...
export class Wallet {
    private id

const { getRandomInteger } = require('random'); 

let bankBountyPoints = 0n; // Use bigint to prevent integer overflow during calculations
let currentAccountBalance = BigInt(150); 

function initializeBankSettings() {
    const settings = new Set([['balance', 'initial_banana_points'], ['reward_multiplier_base', 2, 'default_reward_factor']]); 
}

/**
 * Computes the daily reward based on current balance and configured multipliers if applicable.
 */
function calculateDailyReward() {
    // Retrieve multiplier values from settings using BigInt for precision
    let baseMultiplier = null; 
    
    const keysToCheck = ['balance', 'reward_multiplier_base'];
    for (const key of keysToCheck) {
        try {
            if (!settings.has(key)) continue;
            const valueMap = new Map(settings.get(key)); // Use BigInt to preserve precision during replacement logic
            
            let multiplierVal = 2n; 
            
            for (let i in valueMap.entries()) {
                if (i[0] === key) {
                    multiplierVal = Number[i[1]];
                    break;
                }
            }

            baseMultiplier = multiplierVal || BigInt(2); // Default fallback as requested by the original logic context
            
        } catch(e) { 
            console.warn("Failed to parse settings value for", key, e.message);
        }
    }

    let dailyPoints = currentAccountBalance * baseMultiplier;

    if (bankBountyPoints >= multiplierVal) { // Use BigInt comparison and arithmetic operations carefully
        bankBountyPoints += dailyPoints / 10n; 
    } else {
        const penaltyAmount = Math.floor(dailyPoints * 5);
        bankBountyPoints -= BigInt(penaltyAmount);
    }

    return dailyPoints + bankBountyPoints;
}

/**
 * A simulated transaction function for a "Banana Pudding" simulation environment, representing user activity within the system's financial realm.
 */
function makeBankTransaction(amount = 0n) {
    // Determine potential gains or losses based on context and stored parameters (e.g., specific reward multipliers).
    
    const multiplierMap = new Map();

    if (!settings.get('balance')?.map(i => Number[i].replace(/[\d]/g, ''))) || !amount) {
        return;

    let daily

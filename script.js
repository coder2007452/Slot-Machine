let balance = 0;
let turnCounter = 0;
const MAX_LINES = 10;
const MAX_BET = 100000;
const MIN_BET = 10;

const symbolCount = {
  A: 8,
  B: 10,
  C: 8,
  D: 6,
};

const symbolValue = {
  A: 15,
  B: 12,
  C: 8,
  D: 5,
};

function deposit(amount) {
  if (amount > 0) {
    balance += amount;
    document.getElementById(
      "balance-display"
    ).innerText = `💰 Balance: ₹${balance}`;
  }
}

function getSlotMachineSpin(rows, cols, symbols, forceWin = false) {
  const allSymbols = [];
  for (const [symbol, count] of Object.entries(symbols)) {
    allSymbols.push(...Array(count).fill(symbol));
  }

  const columns = [];
  if (forceWin) {
    const winSymbol = allSymbols[Math.floor(Math.random() * allSymbols.length)];
    for (let i = 0; i < cols; i++) {
      columns.push(Array(rows).fill(winSymbol));
    }
  } else {
    for (let i = 0; i < cols; i++) {
      columns.push(
        [...Array(rows)].map(
          () => allSymbols[Math.floor(Math.random() * allSymbols.length)]
        )
      );
    }
  }

  return columns;
}

function checkWinnings(columns, lines, bet, values) {
  let winnings = 0;
  const winningsLines = [];
  let consolationPrize = 0;

  const maxValidLines = Math.min(lines, 5);
  const diagonals = [
    Array.from({ length: Math.min(5, 5) }, (_, i) => columns[i][i]),
    Array.from({ length: Math.min(5, 5) }, (_, i) => columns[i][5 - i - 1]),
  ];

  for (let line = 0; line < maxValidLines; line++) {
    const symbol = columns[0][line];
    const matchingCount = columns.filter((col) => col[line] === symbol).length;

    if (matchingCount === 5) {
      winnings += values[symbol] * bet;
      winningsLines.push(`Row ${line + 1}`);
    } else if (matchingCount >= 4) {
      consolationPrize += values[symbol] * (bet / 4);
    }
  }

  diagonals.forEach((diag, idx) => {
    const symbol = diag[0];
    if (diag.every((sym) => sym === symbol)) {
      winnings += values[symbol] * bet;
      winningsLines.push(`Diagonal ${idx + 1}`);
    } else if (diag.filter((sym) => sym === symbol).length >= 4) {
      consolationPrize += values[symbol] * (bet / 4);
    }
  });

  winnings += consolationPrize;
  return { winnings, winningsLines };
}

document.getElementById("deposit-btn").addEventListener("click", () => {
  const depositAmount = parseInt(
    document.getElementById("deposit-input").value
  );
  deposit(depositAmount);
});

document.getElementById("spin-btn").addEventListener("click", () => {
  const bet = parseInt(document.getElementById("bet-input").value);
  const lines = parseInt(document.getElementById("lines-input").value);
  const totalBet = bet * lines;

  if (totalBet > balance) {
    document.getElementById(
      "result"
    ).innerText = `❌ Insufficient funds. Current balance: ₹${balance}`;
    return;
  }

  turnCounter += 1;
  const forceWin = turnCounter % 2 === 0 || turnCounter % 4 === 0;
  const slots = getSlotMachineSpin(5, 5, symbolCount, forceWin);
  const { winnings, winningsLines } = checkWinnings(
    slots,
    lines,
    bet,
    symbolValue
  );

  document.getElementById("result").innerText =
    winnings > 0
      ? `🎉 You won ₹${winnings}! ${winningsLines.join(", ")}`
      : "❌ No win this time!";

  balance += winnings - totalBet;
  document.getElementById(
    "balance-display"
  ).innerText = `💰 Balance: ₹${balance}`;
});

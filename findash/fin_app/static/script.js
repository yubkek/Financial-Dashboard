function getBalance() {
    fetch('/overview')
        .then(response => response.json())
        .then(data => {
            // update the HTML with balance value
            const balanceElement = document.getElementById('balanceValue');
            balanceElement.textContent = `$${data.balance.toFixed(2)}`;
        })
        .catch(error => {
            console.error('Error fetching balance:', error);
        });
}

// Auto-refresh balance every 2 seconds
window.onload = function() {
    getBalance();
    setInterval(getBalance, 2000);
};
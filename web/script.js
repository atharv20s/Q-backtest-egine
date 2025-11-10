document.getElementById('backtest-form').addEventListener('submit', async(e) => {
    e.preventDefault();

    const fast = parseInt(document.getElementById('fast').value);
    const slow = parseInt(document.getElementById('slow').value);
    const leverage = parseFloat(document.getElementById('leverage').value);
    const seed = document.getElementById('seed').value ? parseInt(document.getElementById('seed').value) : null;

    const response = await fetch('http://127.0.0.1:8000/run_backtest', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ fast, slow, leverage, seed, notes: "Run from web dashboard" })
    });

    const data = await response.json();
    document.getElementById('results').classList.remove('hidden');
    document.getElementById('metrics').textContent = JSON.stringify(data.metrics, null, 2);
    document.getElementById('summary').textContent = data.summary;
    document.getElementById('chart').src = 'http://127.0.0.1:8000/static/equity.png?' + new Date().getTime();
});
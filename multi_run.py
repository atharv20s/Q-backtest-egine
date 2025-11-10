import os

for i in range(10):
    print(f"\n🎯 RUN {i+1}")
    os.system("python make_toy_prices.py")
    os.system("python run_backtest.py")

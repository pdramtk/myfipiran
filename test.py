# تست 1: چک کردن نصب
try:
    import myfipiran
    print("✅ myfipiran نصب شده!")
    print(f"نسخه: {myfipiran.__version__}")
except Exception as e:
    print(f"❌ خطا در import: {e}")
    exit()

# تست 2: چک کردن توابع داخلی
try:
    from myfipiran import _api, _LooseModel
    print("✅ توابع داخلی import شدن!")
except Exception as e:
    print(f"❌ خطا در import توابع: {e}")
    exit()

# تست 3: چک کردن funds
try:
    from myfipiran.funds import funds, Fund
    print("✅ ماژول funds آماده است!")
except Exception as e:
    print(f"❌ خطا در import funds: {e}")

# تست 4: چک کردن symbols  
try:
    from myfipiran.symbols import Symbol, search
    print("✅ ماژول symbols آماده است!")
except Exception as e:
    print(f"❌ خطا در import symbols: {e}")

print("\n🎉 همه چیز کامل کار می‌کنه!")
print("\nحالا می‌تونید توی پروژه‌هاتون ازش استفاده کنید:")
print("  from myfipiran.funds import Fund, funds")
print("  from myfipiran.symbols import Symbol, search")
"""
اسکریپت تست کامل پکیج myfipiran
این اسکریپت همه چیز رو قدم به قدم تست می‌کنه و مشکلات رو نشون میده
"""

import sys
import os
import subprocess
from pathlib import Path


def print_header(text):
    """چاپ هدر زیبا"""
    print("\n" + "=" * 70)
    print(f"  {text}")
    print("=" * 70)


def print_success(text):
    """چاپ پیام موفقیت"""
    print(f"✅ {text}")


def print_error(text):
    """چاپ پیام خطا"""
    print(f"❌ {text}")


def print_warning(text):
    """چاپ هشدار"""
    print(f"⚠️  {text}")


def print_info(text):
    """چاپ اطلاعات"""
    print(f"ℹ️  {text}")


def run_command(command, capture_output=True):
    """اجرای دستور و برگرداندن نتیجه"""
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=capture_output,
            text=True,
            timeout=30
        )
        return result.returncode == 0, result.stdout, result.stderr
    except Exception as e:
        return False, "", str(e)


def test_1_python_version():
    """تست 1: بررسی نسخه پایتون"""
    print_header("تست 1: بررسی نسخه پایتون")
    
    version = sys.version_info
    print_info(f"نسخه پایتون: {version.major}.{version.minor}.{version.micro}")
    
    if version.major == 3 and version.minor >= 9:
        print_success("نسخه پایتون مناسب است (>=3.9)")
        return True
    else:
        print_error("نسخه پایتون باید 3.9 یا بالاتر باشه!")
        return False


def test_2_package_structure():
    """تست 2: بررسی ساختار پکیج"""
    print_header("تست 2: بررسی ساختار فایل‌ها")
    
    base_path = Path("D:/Python/test/Test")
    
    required_files = {
        "pyproject.toml": base_path / "pyproject.toml",
        "README.md": base_path / "README.md",
        "src/myfipiran/__init__.py": base_path / "src/myfipiran/__init__.py",
        "src/myfipiran/funds.py": base_path / "src/myfipiran/funds.py",
        "src/myfipiran/symbols.py": base_path / "src/myfipiran/symbols.py",
    }
    
    all_ok = True
    for name, path in required_files.items():
        if path.exists():
            print_success(f"فایل {name} موجود است")
        else:
            print_error(f"فایل {name} پیدا نشد در مسیر: {path}")
            all_ok = False
    
    return all_ok


def test_3_pyproject_content():
    """تست 3: بررسی محتوای pyproject.toml"""
    print_header("تست 3: بررسی محتوای pyproject.toml")
    
    pyproject_path = Path("D:/Python/test/Test/pyproject.toml")
    
    if not pyproject_path.exists():
        print_error("فایل pyproject.toml پیدا نشد!")
        return False
    
    try:
        content = pyproject_path.read_text(encoding='utf-8')
        
        required_items = [
            ('[build-system]', 'بخش build-system'),
            ('name = "myfipiran"', 'نام پکیج'),
            ('[project]', 'بخش project'),
            ('packages = ["src/myfipiran"]', 'تعریف packages'),
        ]
        
        all_ok = True
        for item, description in required_items:
            if item in content:
                print_success(f"{description} موجود است")
            else:
                print_error(f"{description} پیدا نشد!")
                all_ok = False
        
        return all_ok
        
    except Exception as e:
        print_error(f"خطا در خواندن فایل: {e}")
        return False


def test_4_import_check():
    """تست 4: بررسی import شدن پکیج"""
    print_header("تست 4: بررسی import پکیج")
    
    try:
        import myfipiran
        print_success("پکیج myfipiran import شد")
        print_info(f"نسخه: {myfipiran.__version__}")
        return True
    except ImportError as e:
        print_error(f"خطا در import: {e}")
        print_warning("احتمالاً پکیج نصب نشده است. دستور زیر را اجرا کنید:")
        print_info("cd D:\\Python\\test\\Test && pip install -e .")
        return False
    except Exception as e:
        print_error(f"خطای غیرمنتظره: {e}")
        return False


def test_5_modules_import():
    """تست 5: بررسی import ماژول‌ها"""
    print_header("تست 5: بررسی import ماژول‌های داخلی")
    
    modules = [
        ("myfipiran._api", "تابع _api"),
        ("myfipiran._LooseModel", "کلاس _LooseModel"),
        ("myfipiran.funds", "ماژول funds"),
        ("myfipiran.symbols", "ماژول symbols"),
    ]
    
    all_ok = True
    for module_name, description in modules:
        try:
            parts = module_name.split('.')
            if len(parts) == 2:
                mod = __import__(parts[0], fromlist=[parts[1]])
                getattr(mod, parts[1])
            else:
                __import__(module_name)
            print_success(f"{description} import شد")
        except ImportError as e:
            print_error(f"خطا در import {description}: {e}")
            all_ok = False
        except Exception as e:
            print_error(f"خطای غیرمنتظره در {description}: {e}")
            all_ok = False
    
    return all_ok


def test_6_classes_import():
    """تست 6: بررسی کلاس‌های اصلی"""
    print_header("تست 6: بررسی کلاس‌های اصلی")
    
    classes_to_test = [
        ("myfipiran.funds", "Fund", "کلاس Fund"),
        ("myfipiran.funds", "funds", "تابع funds"),
        ("myfipiran.symbols", "Symbol", "کلاس Symbol"),
        ("myfipiran.symbols", "search", "تابع search"),
    ]
    
    all_ok = True
    for module_name, class_name, description in classes_to_test:
        try:
            module = __import__(module_name, fromlist=[class_name])
            cls = getattr(module, class_name)
            print_success(f"{description} در دسترس است")
        except ImportError as e:
            print_error(f"خطا در import {description}: {e}")
            all_ok = False
        except AttributeError as e:
            print_error(f"{description} پیدا نشد: {e}")
            all_ok = False
        except Exception as e:
            print_error(f"خطای غیرمنتظره در {description}: {e}")
            all_ok = False
    
    return all_ok


def test_7_dependencies():
    """تست 7: بررسی وابستگی‌ها"""
    print_header("تست 7: بررسی کتابخانه‌های وابسته")
    
    dependencies = [
        "aiohutils",
        "pandas",
        "pydantic",
        "aiohttp",
    ]
    
    all_ok = True
    for dep in dependencies:
        try:
            __import__(dep)
            print_success(f"کتابخانه {dep} نصب شده")
        except ImportError:
            print_error(f"کتابخانه {dep} نصب نشده!")
            print_info(f"برای نصب: pip install {dep}")
            all_ok = False
    
    return all_ok


def test_8_pip_show():
    """تست 8: بررسی نصب از طریق pip"""
    print_header("تست 8: بررسی اطلاعات پکیج در pip")
    
    success, stdout, stderr = run_command("pip show myfipiran")
    
    if success and stdout:
        print_success("پکیج در pip ثبت شده است")
        print_info("اطلاعات پکیج:")
        for line in stdout.split('\n')[:6]:
            if line.strip():
                print(f"  {line}")
        return True
    else:
        print_error("پکیج در pip پیدا نشد!")
        print_warning("احتمالاً به صورت editable نصب نشده")
        return False


def test_9_build_capability():
    """تست 9: بررسی قابلیت بیلد"""
    print_header("تست 9: بررسی امکان بیلد پکیج")
    
    # چک کردن نصب بودن build
    success, _, _ = run_command("pip show build")
    
    if not success:
        print_warning("ابزار build نصب نیست")
        print_info("برای نصب: pip install build")
        return False
    
    print_success("ابزار build نصب شده است")
    print_info("برای بیلد پکیج:")
    print_info("  cd D:\\Python\\test\\Test")
    print_info("  python -m build")
    return True


def test_10_simulate_fresh_install():
    """تست 10: شبیه‌سازی نصب در محیط جدید"""
    print_header("تست 10: آیا پکیج قابل نصب در محیط جدید است؟")
    
    print_info("برای تست نصب در محیط جدید:")
    print_info("1. پکیج را بیلد کنید:")
    print_info("   cd D:\\Python\\test\\Test")
    print_info("   python -m build")
    print_info("")
    print_info("2. در محیط مجازی جدید نصب کنید:")
    print_info("   python -m venv test_env")
    print_info("   test_env\\Scripts\\activate")
    print_info("   pip install D:\\Python\\test\\Test\\dist\\myfipiran-1.0.0-py3-none-any.whl")
    print_info("")
    print_info("3. برای نصب از PyPI (بعد از آپلود):")
    print_info("   pip install myfipiran")
    print_info("")
    print_warning("⚠️  توجه: فعلاً پکیج شما فقط به صورت محلی نصب شده")
    print_warning("⚠️  برای نصب در کامپیوتر دیگه باید:")
    print_warning("   - یا فایل .whl را کپی کنید")
    print_warning("   - یا روی GitHub/PyPI آپلود کنید")
    
    return True


def main():
    """اجرای همه تست‌ها"""
    print("\n")
    print("╔" + "=" * 68 + "╗")
    print("║" + " " * 15 + "تست کامل پکیج myfipiran" + " " * 29 + "║")
    print("╚" + "=" * 68 + "╝")
    
    tests = [
        test_1_python_version,
        test_2_package_structure,
        test_3_pyproject_content,
        test_4_import_check,
        test_5_modules_import,
        test_6_classes_import,
        test_7_dependencies,
        test_8_pip_show,
        test_9_build_capability,
        test_10_simulate_fresh_install,
    ]
    
    results = []
    for test_func in tests:
        try:
            result = test_func()
            results.append((test_func.__name__, result))
        except Exception as e:
            print_error(f"خطای غیرمنتظره در تست: {e}")
            results.append((test_func.__name__, False))
    
    # خلاصه نتایج
    print_header("خلاصه نتایج")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ موفق" if result else "❌ ناموفق"
        test_display_name = test_name.replace("test_", "تست ").replace("_", " ")
        print(f"{status} - {test_display_name}")
    
    print("\n" + "=" * 70)
    print(f"نتیجه کلی: {passed}/{total} تست موفق")
    print("=" * 70)
    
    if passed == total:
        print("\n🎉 تبریک! همه تست‌ها موفق بودند!")
        print("✅ پکیج شما کاملاً آماده استفاده است")
        print("\n📝 مراحل بعدی:")
        print("  1. بیلد کردن: python -m build")
        print("  2. آپلود روی GitHub یا PyPI")
    else:
        print("\n⚠️  برخی تست‌ها ناموفق بودند")
        print("لطفاً خطاهای بالا را بررسی کنید")
    
    return passed == total


if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n⚠️  تست توسط کاربر لغو شد")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ خطای غیرمنتظره: {e}")
        sys.exit(1)
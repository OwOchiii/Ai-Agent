from functions.get_files_info import get_files_info


def print_result(label, result):
    print(label)
    if not result:
        print("  (empty)")
        return

    for line in result.splitlines():
        if line.startswith("-"):
            print(f"  {line}")
        else:
            print(f"    {line}")


def main():
    result_current = get_files_info("calculator", ".")
    print_result("Result for current directory:", result_current)
    print()

    result_pkg = get_files_info("calculator", "pkg")
    print_result("Result for 'pkg' directory:", result_pkg)
    print()

    result_bin = get_files_info("calculator", "/bin")
    print_result("Result for '/bin' directory:", result_bin)
    print()

    result_parent = get_files_info("calculator", "../")
    print_result("Result for '../' directory:", result_parent)


if __name__ == "__main__":
    main()


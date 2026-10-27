class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"

        res = [0] * (len(num1) + len(num2))
        products = []

        # Step 1: Generate partial products
        for n in reversed(num2):
            partial = []
            remainder = 0

            for m in reversed(num1):
                total = (int(n) * int(m)) + remainder

                partial.append(total % 10)
                remainder = total // 10

            if remainder > 0:
                partial.append(remainder)

            products.append(partial)

        # Step 2: Add partial products with offsets
        offset = 0

        for product in products:
            start_pos = len(res) - offset - 1
            remainder = 0

            for value in product:
                total = res[start_pos] + value + remainder

                res[start_pos] = total % 10
                remainder = total // 10

                start_pos -= 1

            while remainder > 0:
                total = res[start_pos] + remainder

                res[start_pos] = total % 10
                remainder = total // 10

                start_pos -= 1

            offset += 1

        # Step 3: Remove leading zeros
        str_res = ''.join(map(str, res))

        for i in range(len(str_res)):
            if str_res[i] != "0":
                return str_res[i:]

        return "0"
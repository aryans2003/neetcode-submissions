class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # return an array where output[i] is the product of all elems of nums except nums [i]
        # dict for products, key: number, value: product of all other elems
        products = []
        product = 1 # int elem for total product of nums
        zero_count = 0 # count for total zeros
        for num in nums: # loop thru nums to get product
            if num != 0: # if not zero (normal)
                product *= num # calc product of all elems like normal
            else: # if we have a zero
                zero_count += 1 # skip and increment our count of zeros
        # print(product)
        for num in nums: # loop again
            if zero_count > 1:  # if we have zeros
                    products.append(0) # if > 1 zero, everything zero
            elif zero_count == 1: # if we only have ONE zero
                if num == 0: # if at the num that is 0
                    products.append(product) # zero's position is product, everything else is 0
                else: # nonzero pos
                    products.append(0) # everything else gets zero
            else: # if normal, no zeros
                products.append(int(product / num)) # normal computation
        # print(products)
        return products # return
                
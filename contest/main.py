def array_diff(a: list, b: list) -> list:
    """Решение для Задачи 1"""
    result = []
    for i in a:
        if i not in b:
            result.append(i)
    return result 

def sum_pairs(nums: list, sum: int) -> list:
    """Решение для Задачи 2"""
    super_set = set()
    for x in nums:
        y = sum - x
        if y in super_set:
            return [y, x]
        super_set.add(x)
    return None

def remove_duplicate_ids(obj: dict) -> dict:
    """Решение для Задачи 3"""
    all_keys = sorted(obj.keys(), key = int)
    all_keys = all_keys[::-1]
    result_dict = {}
    all_elements = set()

    for key in all_keys:
        original = obj[key]
        new_list = []

        for i in original:
            if i not in all_elements:
                new_list.append(i)
                all_elements.add(i)
        result_dict[key] = new_list
    sorted_result = sorted(result_dict.items(), 
                           key = lambda x: int(x[0]))
    return dict(sorted_result)

# В данной функции определите самостоятельно, что она принимает, а что возвращает
def lazy(n):
    """Решение для Задачи 4"""
    def lazy_func(func):
        count = 0

        def wrapper(*args, **kwargs):
            nonlocal count
            count += 1
            
            if n > 1:
                runner = (count - 1) % n == 0
            elif n == 1:
                runner = True
            elif n < 0:
                runner = count % (n * (-1)) != 0
            else:
                runner = False
            
            if runner:
                return func(*args, **kwargs)
            else:
                return None
            
        return wrapper
    
    return lazy_func

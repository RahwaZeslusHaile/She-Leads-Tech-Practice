def reverse(text: str)-> str:
    if len(text) <=1:
        return text
    return  reverse(text[1:]) + text[0:1] 
print(reverse(""))
print(reverse("a"))
print(reverse("hello"))
print(reverse("awhaR"))
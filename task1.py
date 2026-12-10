products=["apple","brinjal","soap","car","bat","mobile"]
sample_product=("car",3000000,"automobile")
for i in range(len(products)):
    if i ==1 or i==len(products)-1:
        print(products[i])
new_products=["tab","laptop"]
print(products.extend(new_products))
##optional 
sample_product_list=list(sample_product)
sample_product_list=["car",4000000,"automobile"]
sample_product2=tuple(sample_product_list)
print(sample_product2)


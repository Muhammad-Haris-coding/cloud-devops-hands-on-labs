#!/bin/bash"
number=(20 12 45 3 90)
sum=0
for n in "${number[@]}"; do
	sum=$((sum+n))
done
echo "sum : $sum"

sorted=($(printf '%s\n' "${number[@]}" | sort -n))
echo "Sorted: ${sorted[@]}"

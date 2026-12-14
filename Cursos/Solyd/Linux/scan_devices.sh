#!/bin/bash
for ((i=1;i<= 254;i++))
do
    ping -c 1 "192.168.1.$i" | grep ttl | cut -d " " -f 4 >> devices.txt &
done
wait
echo "Scan realizado! - Lendo o devices.txt"
cat devices.txt
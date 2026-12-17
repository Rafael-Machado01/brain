for palavra in $( cat dns_wordlist.txt )
do
host $palavra.bancocn.com
done

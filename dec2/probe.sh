# usage: probe.sh dir slug start end
for i in $(seq $3 $4); do c=$(curl -s -o /dev/null -w "%{http_code}" "https://photos.classiccars.com/cc-temp/listing/$1/$i-$2.jpg"); [ "$c" = 200 ] && echo "https://photos.classiccars.com/cc-temp/listing/$1/$i-$2.jpg"; done

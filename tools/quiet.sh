#!/bin/bash
# exit 0 when this server has room for one more render: load under half the cores (now and over 5 min) and 9 GB of memory free.
# One render takes about 2 cores and 4 GB; Flow lanes, downloads and speech checks always come first.
awk -v c="$(nproc)" 'NR==FNR{a=$1;b=$2;nextfile} /^MemAvailable/{m=$2/1048576} END{exit !(a<c/2 && b<c/2 && m>=9)}' /proc/loadavg /proc/meminfo

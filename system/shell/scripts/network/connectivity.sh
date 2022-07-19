#!/bin/bash

endpoint=$1

if ping -c 1 $endpoint > /dev/null
then
   echo "OK"
   exit 0
else
   echo "NO OK"
   exit 2
fi

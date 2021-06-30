#!/bin/bash

##
# Test internet connection
##

if ping -c 1 1.1 > /dev/null
then
   echo "OK"
   exit 0
else
   echo "NO OK"
   exit 2
fi

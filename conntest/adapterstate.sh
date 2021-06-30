#!/bin/bash

iface=$1

if [[ $iface == 'enp3s0' || $iface == 'enp2s0' ]]
then
  nmcli device show $iface | grep GENERAL.STATE
else
  echo 'Wrong interface'
  exit 2
fi

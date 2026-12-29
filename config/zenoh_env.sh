#!/usr/bin/env bash
# Helper for ROS 2 Jazzy over Zenoh with ROBOTIS AI Worker
export RMW_IMPLEMENTATION=rmw_zenoh_cpp
export ROS_DOMAIN_ID=30
echo "Configured ROS 2 Jazzy environment: RMW=${RMW_IMPLEMENTATION}, ROS_DOMAIN_ID=${ROS_DOMAIN_ID}"

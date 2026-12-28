#!/bin/bash
umount -R /sys/fs/cgroup; mount -t cgroup2 none /sys/fs/cgroup; mkdir -p /sys/fs/cgroup/lab; echo $$ > /sys/fs/cgroup/lab/cgroup.procs
exec unshare -C bash -c 'umount /sys/fs/cgroup; mount -t cgroup2 none /sys/fs/cgroup; export container=docker; exec /usr/lib/systemd/systemd --log-target=console --show-status=1'

<!-- Source: PHP Documentation, php/doc-en, reference/sem/functions/msg-set-queue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

msg_set_queue

Set information in the message queue data structure

# Description

    bool msg_set_queue(SysvMessageQueue $queue, array $data)

`msg_set_queue` allows you to change the values of the msg_perm.uid, msg_perm.gid, msg_perm.mode and msg_qbytes fields of the underlying message queue data structure.

Changing the data structure will require that PHP be running as the same user that created the queue, owns the queue (as determined by the existing msg_perm.xxx fields), or be running with root privileges. root privileges are required to raise the msg_qbytes values above the system defined limit.

# Parameters

`queue`  
The message queue.

`data`  
You specify the values you require by setting the value of the keys that you require in the `data` array.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `queue` expects a `SysvMessageQueue` instance now; previously, a `resource` was expected. |

# See Also

msg_remove_queue

msg_receive

msg_stat_queue

msg_get_queue

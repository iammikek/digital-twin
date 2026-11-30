<!-- Source: PHP Documentation, php/doc-en, reference/sem/functions/msg-remove-queue.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

msg_remove_queue

Destroy a message queue

# Description

    bool msg_remove_queue(SysvMessageQueue $queue)

`msg_remove_queue` destroys the message queue specified by the `queue`. Only use this function when all processes have finished working with the message queue and you need to release the system resources held by it.

# Parameters

`queue`  
The message queue.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `queue` expects a `SysvMessageQueue` instance now; previously, a `resource` was expected. |

# See Also

msg_get_queue

msg_receive

msg_stat_queue

msg_set_queue

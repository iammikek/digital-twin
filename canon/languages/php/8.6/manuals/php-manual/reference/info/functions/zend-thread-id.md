<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/zend-thread-id.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

zend_thread_id

Returns a unique identifier for the current thread

# Description

    int zend_thread_id()

This function returns a unique identifier for the current thread.

# Parameters

# Return Values

Returns the thread id as an integer.

# Examples

<div class="example">

<div class="title">

`zend_thread_id` example

</div>

```
<?php
$thread_id = zend_thread_id();

echo 'Current thread id is: ' . $thread_id;
?>

    
```

    Current thread id is: 7864

        

</div>

# Notes

> [!NOTE]
> This function is only available if PHP has been built with ZTS (Zend Thread Safety) support and debug mode (`--enable-debug`).

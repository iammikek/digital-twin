<!-- Source: PHP Documentation, php/doc-en, reference/zookeeper/functions/zookeeper_dispatch.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

zookeeper_dispatch

Calls callbacks for pending operations

# Description

    void zookeeper_dispatch()

The `zookeeper_dispatch` function calls the callbacks passed by operations like Zookeeper::get or Zookeeper::exists.

> [!CAUTION]
> Since version 0.4.0, this function must be called manually to achieve asynchronous operations. If you want that to be done automatically, you also can declare ticks at the beginning of your program.

After PHP 7.1, you can ignore this function. This extension uses EG(vm_interrupt) to implement async dispatch.

# Parameters

# Return Values

# Errors/Exceptions

This method emits PHP warning when callback could not be invoked.

# Examples

<div id="function.zookeeper-dispatch.example.1" class="example">

<div class="title">

zookeeper_dispatch example \#1

</div>

Dispatch callbacks manually.

```
<?php
$client = new Zookeeper();
$client->connect('localhost:2181');
$client->get('/zookeeper', function() {
    echo "Callback was called".PHP_EOL;
});
while(true) {
    sleep(1);
    zookeeper_dispatch();
}
?>

   
```

</div>

<div id="function.zookeeper-dispatch.example.2" class="example">

<div class="title">

zookeeper_dispatch example \#2

</div>

Declare ticks.

```
<?php
declare(ticks=1);

$client = new Zookeeper();
$client->connect('localhost:2181');
$client->get('/zookeeper', function() {
    echo "Callback was called".PHP_EOL;
});
while(true) {
    sleep(1);
}
?>

   
```

</div>

# See Also

Zookeeper::addAuth, Zookeeper::connect, Zookeeper::\_\_construct, Zookeeper::exists, Zookeeper::get, Zookeeper::getChildren, Zookeeper::setWatcher

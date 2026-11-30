<!-- Source: PHP Documentation, php/doc-en, reference/parallel/parallel.future.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Futures

<div data-wrapper="1" role="class">

A Future represents the return value or uncaught exception from a task, and exposes an API for cancellation.

</div>

<div class="example" role="class">

<div class="title">

Example showing Future as return value

</div>

```
<?php
$runtime = new \parallel\Runtime;
$future  = $runtime->run(function(){
    return "World";
});
printf("Hello %s\n", $future->value());
?>

      
```

    Hello World

          

</div>

<div data-wrapper="1" role="class">

The behaviour of a future also allows it to be used as a simple synchronization point even where the task does not return a value explicitly.

</div>

<div class="example" role="class">

<div class="title">

Example showing Future as synchronization point

</div>

```
<?php
$runtime = new \parallel\Runtime;
$future  = $runtime->run(function(){
    echo "in child ";
    for ($i = 0; $i < 500; $i++) {
        if ($i % 10 == 0) {
            echo ".";
        }
    }
    echo " leaving child";
});

$future->value();
echo "\nparent continues\n";
?>

      
```

    in child .................................................. leaving child
    parent continues

          

</div>

# Class synopsis

<div data-wrapper="1" role="class">

parallel\Future

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

parallel\Future

</div>

<div role="class" data-wrapper="1" role="comment">

Resolution

</div>

<div role="class" data-wrapper="1" role="comment">

State

</div>

<div role="class" data-wrapper="1" role="comment">

Cancellation

</div>

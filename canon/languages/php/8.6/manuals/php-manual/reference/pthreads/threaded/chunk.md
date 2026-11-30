<!-- Source: PHP Documentation, php/doc-en, reference/pthreads/threaded/chunk.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Threaded::chunk

Manipulation

# Description

    array Threaded::chunk(int $size, bool $preserve)

Fetches a chunk of the objects property table of the given size, optionally preserving keys

# Parameters

`size`  
The number of items to fetch

`preserve`  
Preserve the keys of members, by default false

# Return Values

An array of items from the objects property table

# Examples

<div class="example">

<div class="title">

Fetch a chunk of the property table

</div>

```
<?php
$safe = new Threaded();

while (count($safe) < 10) {
    $safe[] = count($safe);
}

var_dump($safe->chunk(5));
?>

   
```

    array(5) {
      [0]=>
      int(0)
      [1]=>
      int(1)
      [2]=>
      int(2)
      [3]=>
      int(3)
      [4]=>
      int(4)
    }

       

</div>

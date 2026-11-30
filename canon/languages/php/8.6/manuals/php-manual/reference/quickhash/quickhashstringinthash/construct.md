<!-- Source: PHP Documentation, php/doc-en, reference/quickhash/quickhashstringinthash/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

QuickHashStringIntHash::\_\_construct

Creates a new QuickHashStringIntHash object

# Description

    QuickHashStringIntHash::__construct(int $size, [int $options = 0])

This constructor creates a new `QuickHashStringIntHash`. The size is the amount of bucket lists to create. The more lists there are, the less collisions you will have. Options are also supported.

# Parameters

`size`  
The amount of bucket lists to configure. The number you pass in will be automatically rounded up to the next power of two. It is also automatically limited from `64` to `4194304`.

`options`  
The options that you can pass in are: `QuickHashStringIntHash::CHECK_FOR_DUPES`, which makes sure no duplicate entries are added to the hash and `QuickHashStringIntHash::DO_NOT_USE_ZEND_ALLOC` to not use PHP's internal memory manager.

# Return Values

Returns a new `QuickHashStringIntHash` object.

# Examples

<div class="example">

<div class="title">

`QuickHashStringIntHash::__construct` example

</div>

```
<?php
var_dump( new QuickHashStringIntHash( 1024 ) );
var_dump( new QuickHashStringIntHash( 1024, QuickHashStringIntHash::CHECK_FOR_DUPES ) );
?>

   
```

</div>

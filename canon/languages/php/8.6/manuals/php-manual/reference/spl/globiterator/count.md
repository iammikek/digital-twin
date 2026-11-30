<!-- Source: PHP Documentation, php/doc-en, reference/spl/globiterator/count.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GlobIterator::count

Get the number of directories and files

# Description

    int GlobIterator::count()

Gets the number of directories and files found by the glob expression.

# Parameters

# Return Values

The number of returned directories and files, as an `int`.

# Examples

<div class="example">

<div class="title">

GlobIterator::count example

</div>

```
<?php
$iterator = new GlobIterator('*.xml');

printf("Matched %d item(s)\r\n", $iterator->count());
?>

    
```

    Matched 8 item(s)

        

</div>

# See Also

GlobIterator::\_\_construct, `count`, `glob`

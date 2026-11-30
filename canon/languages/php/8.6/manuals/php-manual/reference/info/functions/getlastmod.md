<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/getlastmod.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

getlastmod

Gets time of last page modification

# Description

    int getlastmod()

Gets the time of the last modification of the main script of execution.

If you're interested in getting the last modification time of a different file, consider using `filemtime`.

# Parameters

# Return Values

Returns the time of the last modification of the current page. The value returned is a Unix timestamp, suitable for feeding to `date`. Returns `false` on error.

# Examples

<div class="example">

<div class="title">

`getlastmod` example

</div>

```
<?php
// outputs e.g. 'Last modified: March 04 1998 20:43:59.'
echo "Last modified: " . date ("F d Y H:i:s.", getlastmod());
?>

    
```

</div>

# See Also

`date`, `getmyuid`, `getmygid`, `get_current_user`, `getmyinode`, `getmypid`, `filemtime`

<!-- Source: PHP Documentation, php/doc-en, reference/filesystem/functions/realpath-cache-size.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

realpath_cache_size

Get realpath cache size

# Description

    int realpath_cache_size()

Get the amount of memory used by the realpath cache.

# Parameters

# Return Values

Returns how much memory realpath cache is using.

# Examples

<div class="example">

<div class="title">

`realpath_cache_size` example

</div>

```
<?php
var_dump(realpath_cache_size());
?>

    
```

    int(412)

        

</div>

# See Also

`realpath_cache_get`, The [realpath_cache_size](#ini.realpath-cache-size) configuration option

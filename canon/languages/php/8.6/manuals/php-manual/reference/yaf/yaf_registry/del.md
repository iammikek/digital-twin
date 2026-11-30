<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_registry/del.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Registry::del

Remove an item from registry

# Description

    bool Yaf_Registry::del(string $name)

Removes an entry from the registry. Removing a name that does not exist is silently accepted.

# Parameters

`name`  
The name of the registry entry.

# Return Values

Always returns `true`.

# Examples

<div class="example">

<div class="title">

Yaf_Registry::del example

</div>

```
<?php
Yaf_Registry::set("redis", new Redis());
var_dump(Yaf_Registry::has("redis"));

var_dump(Yaf_Registry::del("redis"));
var_dump(Yaf_Registry::has("redis"));

/* deleting a missing entry is silently accepted */
var_dump(Yaf_Registry::del("redis"));
?>

   
```

    bool(true)
    bool(true)
    bool(false)
    bool(true)

       

</div>

# See Also

Yaf_Registry::get

Yaf_Registry::set

Yaf_Registry::has

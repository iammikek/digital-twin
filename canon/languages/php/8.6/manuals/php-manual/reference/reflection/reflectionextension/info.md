<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionextension/info.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionExtension::info

Print extension info

# Description

    void ReflectionExtension::info()

Prints out the "`phpinfo`" snippet for the given extension.

# Parameters

# Return Values

Information about the extension.

# Examples

<div class="example">

<div class="title">

ReflectionExtension::info example

</div>

```
<?php
$ext = new ReflectionExtension('mysqli');
$ext->info();
?>

    
```

    mysqli

    MysqlI Support => enabled
    Client API library version => mysqlnd 8.3.17
    Active Persistent Links => 0
    Inactive Persistent Links => 0
    Active Links => 0
    Persistent cache => enabled
    put_hits => 0
    put_misses => 0
    get_hits => 0
    get_misses => 0
    size => 2000
    free_items => 2000
    references => 2

    Directive => Local Value => Master Value
    mysqli.max_links => Unlimited => Unlimited
    mysqli.max_persistent => Unlimited => Unlimited
    mysqli.allow_persistent => On => On
    mysqli.default_host => no value => no value
    mysqli.default_user => no value => no value
    mysqli.default_pw => no value => no value
    mysqli.default_port => 3306 => 3306
    mysqli.default_socket => no value => no value
    mysqli.reconnect => Off => Off
    mysqli.allow_local_infile => On => On
    mysqli.cache_size => 2000 => 2000

        

</div>

# See Also

ReflectionExtension::getName, `phpinfo`

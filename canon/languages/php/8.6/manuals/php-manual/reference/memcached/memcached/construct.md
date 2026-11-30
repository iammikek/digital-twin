<!-- Source: PHP Documentation, php/doc-en, reference/memcached/memcached/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Memcached::\_\_construct

Create a Memcached instance

# Description

<div data-wrapper="1" role="Memcached">

public

</div>

<div data-wrapper="1" role="Memcached">

Memcached::\_\_construct

</div>

<div data-wrapper="1" role="Memcached">

string

</div>

<div data-wrapper="1" role="Memcached">

null

</div>

<div data-wrapper="1" role="Memcached">

persistent_id

</div>

<div data-wrapper="1" role="Memcached">

null

</div>

<div data-wrapper="1" role="Memcached">

callable

</div>

<div data-wrapper="1" role="Memcached">

null

</div>

<div data-wrapper="1" role="Memcached">

callback

</div>

<div data-wrapper="1" role="Memcached">

null

</div>

<div data-wrapper="1" role="Memcached">

string

</div>

<div data-wrapper="1" role="Memcached">

null

</div>

<div data-wrapper="1" role="Memcached">

connection_str

</div>

<div data-wrapper="1" role="Memcached">

null

</div>

Creates a Memcached instance representing the connection to the memcache servers.

# Parameters

`persistent_id`  
By default the Memcached instances are destroyed at the end of the request. To create an instance that persists between requests, use `persistent_id` to specify a unique ID for the instance. All instances created with the same `persistent_id` will share the same connection.

`callback`  
    void callback(Memcached $memcached, string $persistent_id)

The `callback` parameter is called when the connection is established. It should be a valid PHP `callable` that receive the `Memcached` object as its first parameter, and `persistent_id` as its second.

`connection_str`  
This parameter is used to pass additional connection options to the memcache servers, such as a server weight in a cluster.

# Examples

<div class="example">

<div class="title">

Creating a Memcached object

</div>

```
<?php
/* Create a regular instance */
$m = new Memcached();
echo get_class($m);

/* Create a persistent instance */
$m2 = new Memcached('story_pool');
$m3 = new Memcached('story_pool');

/* now $m2 and $m3 share the same connection */
?>

    
```

</div>

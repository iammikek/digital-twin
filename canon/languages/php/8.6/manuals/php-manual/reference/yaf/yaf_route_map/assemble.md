<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_route_map/assemble.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Route_Map::assemble

Assemble a url

# Description

    string Yaf_Route_Map::assemble(array $info, [array $query])

Assemble a url.

# Parameters

`info`  

`query`  

# Return Values

Returns `string` on success or `null` on failure.

# Errors/Exceptions

May throw `Yaf_Exception_TypeError`.

# Examples

<div class="example">

<div class="title">

`Yaf_Route_Map::assemble`example

</div>

```
<?php

$router = new Yaf_Router();

$route  = new Yaf_Route_Map();

$router->addRoute("map", $route);

var_dump($router->getRoute('map')->assemble(
                        array(
                                ':c' => 'foo_bar'
                        ),
                        array(
                                'tkey1' => 'tval1',
                                'tkey2' => 'tval2'
                        )
                   )
);

$route = new Yaf_Route_Map(true, '_');
$router->addRoute("map", $route);

var_dump($router->getRoute('map')->assemble(
                        array(
                                ':a' => 'foo_bar'
                        ),
                        array(
                                'tkey1' => 'tval1',
                                'tkey2' => 'tval2'
                        )
                   )
);

   
```

    string(%d) "/foo/bar?tkey1=tval1&tkey2=tval2"
    string(%d) "/foo/bar/_/tkey1/tval1/tkey2/tval2"

       

</div>

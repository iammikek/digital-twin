<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf-router.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`Yaf_Router` is the standard framework router. Routing is the process of taking a URI endpoint (that part of the URI which comes after the base URI: see Yaf_Request_Abstract::setBaseUri) and decomposing it into parameters to determine which module, controller, and action of that controller should receive the request. This values of the module, controller, action and other parameters are packaged into a `Yaf_Request_Abstract` object which is then processed by `Yaf_Dispatcher`. Routing occurs only once: when the request is initially received and before the first controller is dispatched. `Yaf_Router` is designed to allow for mod_rewrite-like functionality using pure PHP structures. It is very loosely based on Ruby on Rails routing and does not require any prior knowledge of webserver URL rewriting. It is designed to work with a single Apache mod_rewrite rule (one of):

</div>

<div class="example" role="class">

<div class="title">

Rewrite rule for Apache

</div>

```
RewriteEngine on
RewriteRule !\.(js|ico|gif|jpg|png|css|html)$ index.php

   
```

</div>

<div data-wrapper="1" role="class">

or (preferred):

</div>

<div class="example" role="class">

<div class="title">

Rewrite rule for Apache

</div>

```
RewriteEngine On
RewriteCond %{REQUEST_FILENAME} -s [OR]
RewriteCond %{REQUEST_FILENAME} -l [OR]
RewriteCond %{REQUEST_FILENAME} -d
RewriteRule ^.*$ - [NC,L]
RewriteRule ^.*$ index.php [NC,L]

   
```

</div>

<div data-wrapper="1" role="class">

If using Lighttpd, the following rewrite rule is valid:

</div>

<div class="example" role="class">

<div class="title">

Rewrite rule for Lighttpd

</div>

```
url.rewrite-once = (
  ".*\?(.*)$" => "/index.php?$1",
  ".*\.(js|ico|gif|jpg|png|css|html)$" => "$0",
  "" => "/index.php"
)

   
```

</div>

<div data-wrapper="1" role="class">

If using Nginx, use the following rewrite rule:

</div>

<div class="example" role="class">

<div class="title">

Rewrite rule for Nginx

</div>

```
server {
  listen ****;
  server_name  yourdomain.com;
  root   document_root;
  index  index.php index.html;

  if (!-e $request_filename) {
    rewrite ^/(.*)  /index.php/$1 last;
  }
}

   
```

</div>

# Default route

<div data-wrapper="1" role="class">

`Yaf_Router` comes preconfigured with a default route `Yaf_Route_Static`, which will match URIs in the shape of controller/action. Additionally, a module name may be specified as the first path element, allowing URIs of the form module/controller/action. Finally, it will also match any additional parameters appended to the URI by default - controller/action/var1/value1/var2/value2.

</div>

> [!NOTE]
> Module name must be defined in config, considering application.module="Index,Foo,Bar", in this case, only index, foo and bar can be considered as a module name. if doesn't config, there is only one module named "Index".

<div data-wrapper="1" role="class">

Some examples of how such routes are matched:

</div>

<div class="example" role="class">

<div class="title">

`Yaf_Route_Static`(default route)example

</div>

```
// Assuming the following configure:
$conf = array(
   "application" => array(
      "modules" => "Index,Blog",
   ),
);

Controller only:
http://example/news
    controller == news
Action only(when defined yaf.action_prefer=1 in php.ini)
    action  == news
 
Invalid module maps to controller name:
http://example/foo
    controller == foo
 
Module + controller:
http://example/blog/archive
    module     == blog
    controller == archive
 
Module + controller + action:
http://example/blog/archive/list
    module     == blog
    controller == archive
    action     == list
 
Module + controller + action + params:
http://example/blog/archive/list/sort/alpha/date/desc
    module     == blog
    controller == archive
    action     == list
    sort       == alpha
    date       == desc

   
```

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Yaf_Router

</div>

<div data-wrapper="1" role="class">

Yaf_Router

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_routes

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

\_current

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`_routes`  
registered routes stack

`_current`  
after routing phase, this indicated the name of which route is used to route current request. you can get this name by Yaf_Router::getCurrentRoute.

</div>

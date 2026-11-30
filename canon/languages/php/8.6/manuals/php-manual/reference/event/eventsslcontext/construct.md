<!-- Source: PHP Documentation, php/doc-en, reference/event/eventsslcontext/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventSslContext::\_\_construct

Constructs an OpenSSL context for use with Event classes

# Description

    EventSslContext::__construct(string $method, string $options)

Creates SSL context holding pointer to `SSL_CTX` (see the system manual).

# Parameters

`method`  
One of [ `EventSslContext::*_METHOD` constants](#eventsslcontext.constants).

`options`  
Associative array of SSL context options One of [ `EventSslContext::OPT_*` constants](#eventsslcontext.constants).

# Examples

<div class="example">

<div class="title">

`EventSslContext::__construct` example

</div>

```
<?php
$ctx = new EventSslContext(EventSslContext::SSLv3_SERVER_METHOD, array(
     EventSslContext::OPT_LOCAL_CERT        => $local_cert,
     EventSslContext::OPT_LOCAL_PK          => $local_pk,
     EventSslContext::OPT_PASSPHRASE        => "echo server",
     EventSslContext::OPT_VERIFY_PEER       => true,
     EventSslContext::OPT_ALLOW_SELF_SIGNED => false,
));
?>

   
```

</div>

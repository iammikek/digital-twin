<!-- Source: PHP Documentation, php/doc-en, reference/event/eventsslcontext.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Represents `SSL_CTX` structure. Provides methods and properties to configure the SSL context.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

EventSslContext

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

EventSslContext

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventSslContext::SSLv2_CLIENT_METHOD

</div>

<div data-wrapper="1" role="class">

1

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventSslContext::SSLv3_CLIENT_METHOD

</div>

<div data-wrapper="1" role="class">

2

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventSslContext::SSLv23_CLIENT_METHOD

</div>

<div data-wrapper="1" role="class">

3

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventSslContext::TLS_CLIENT_METHOD

</div>

<div data-wrapper="1" role="class">

4

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventSslContext::SSLv2_SERVER_METHOD

</div>

<div data-wrapper="1" role="class">

5

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventSslContext::SSLv3_SERVER_METHOD

</div>

<div data-wrapper="1" role="class">

6

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventSslContext::SSLv23_SERVER_METHOD

</div>

<div data-wrapper="1" role="class">

7

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventSslContext::TLS_SERVER_METHOD

</div>

<div data-wrapper="1" role="class">

8

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventSslContext::OPT_LOCAL_CERT

</div>

<div data-wrapper="1" role="class">

1

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventSslContext::OPT_LOCAL_PK

</div>

<div data-wrapper="1" role="class">

2

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventSslContext::OPT_PASSPHRASE

</div>

<div data-wrapper="1" role="class">

3

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventSslContext::OPT_CA_FILE

</div>

<div data-wrapper="1" role="class">

4

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventSslContext::OPT_CA_PATH

</div>

<div data-wrapper="1" role="class">

5

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventSslContext::OPT_ALLOW_SELF_SIGNED

</div>

<div data-wrapper="1" role="class">

6

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventSslContext::OPT_VERIFY_PEER

</div>

<div data-wrapper="1" role="class">

7

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventSslContext::OPT_VERIFY_DEPTH

</div>

<div data-wrapper="1" role="class">

8

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EventSslContext::OPT_CIPHERS

</div>

<div data-wrapper="1" role="class">

9

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

local_cert

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

local_pk

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`local_cert`  
Path to local certificate file on filesystem. It must be a PEM-encoded file which contains certificate. It can optionally contain the certificate chain of issuers.

`local_pk`  
Path to local private key file

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`EventSslContext::SSLv2_CLIENT_METHOD`  
SSLv2 client method. See `SSL_CTX_new(3)` man page.

`EventSslContext::SSLv3_CLIENT_METHOD`  
SSLv3 client method. See `SSL_CTX_new(3)` man page.

`EventSslContext::SSLv23_CLIENT_METHOD`  
SSLv23 client method. See `SSL_CTX_new(3)` man page.

`EventSslContext::TLS_CLIENT_METHOD`  
TLS client method. See `SSL_CTX_new(3)` man page.

`EventSslContext::SSLv2_SERVER_METHOD`  
SSLv2 server method. See `SSL_CTX_new(3)` man page.

`EventSslContext::SSLv3_SERVER_METHOD`  
SSLv3 server method. See `SSL_CTX_new(3)` man page.

`EventSslContext::SSLv23_SERVER_METHOD`  
SSLv23 server method. See `SSL_CTX_new(3)` man page.

`EventSslContext::TLS_SERVER_METHOD`  
TLS server method. See `SSL_CTX_new(3)` man page.

`EventSslContext::OPT_LOCAL_CERT`  
Key for an item of the options' array used in EventSslContext::\_\_construct. The option points to path of local certificate.

`EventSslContext::OPT_LOCAL_PK`  
Key for an item of the options' array used in EventSslContext::\_\_construct. The option points to path of the private key.

`EventSslContext::OPT_PASSPHRASE`  
Key for an item of the options' array used in EventSslContext::\_\_construct. Represents passphrase of the certificate.

`EventSslContext::OPT_CA_FILE`  
Key for an item of the options' array used in EventSslContext::\_\_construct. Represents path of the certificate authority file.

`EventSslContext::OPT_CA_PATH`  
Key for an item of the options' array used in EventSslContext::\_\_construct. Represents path where the certificate authority file should be searched for.

`EventSslContext::OPT_ALLOW_SELF_SIGNED`  
Key for an item of the options' array used in EventSslContext::\_\_construct. Represents option that allows self-signed certificates.

`EventSslContext::OPT_VERIFY_PEER`  
Key for an item of the options' array used in EventSslContext::\_\_construct. Represents option that tells Event to verify peer.

`EventSslContext::OPT_VERIFY_DEPTH`  
Key for an item of the options' array used in EventSslContext::\_\_construct. Represents maximum depth for the certificate chain verification that shall be allowed for the SSL context.

`EventSslContext::OPT_CIPHERS`  
Key for an item of the options' array used in EventSslContext::\_\_construct. Represents the cipher list for the SSL context.

</div>

<!-- Source: PHP Documentation, php/doc-en, reference/yar/yar-concurrent-client.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A static helper that batches remote RPC calls. Calls registered with Yar_Concurrent_Client::call are not sent immediately; they are all dispatched together, in parallel, by Yar_Concurrent_Client::loop.

</div>

<div data-wrapper="1" role="class">

The class is meant for applications that need the results of several remote calls. Only independent calls — ones that do not need each other's results — can be batched this way; when one call depends on the result of another, the two have to run sequentially. Through `Yar_Client` the calls are sent one after another, each paying its full round-trip time; with the concurrent client they are sent at the same time, so the overall waiting time drops to the duration of the single slowest call.

</div>

> [!NOTE]
> Only HTTP(S) services are supported for concurrent calls. They are sent concurrently through curl's multi-handle interface, which the TCP/Unix socket transport does not implement.

# Class synopsis

<div data-wrapper="1" role="class">

Yar_Concurrent_Client

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

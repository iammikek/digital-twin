<!-- Source: PHP Documentation, php/doc-en, reference/zmq/zmqcontext/ispersistent.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ZMQContext::isPersistent

Whether the context is persistent

# Description

    bool ZMQContext::isPersistent()

Whether the context is persistent. Persistent context is needed for persistent connections as each socket is allocated from a context.

# Parameters

# Return Values

Returns `true` if the context is persistent and `false` if the context is non-persistent.

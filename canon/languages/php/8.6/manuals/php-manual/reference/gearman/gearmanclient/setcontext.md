<!-- Source: PHP Documentation, php/doc-en, reference/gearman/gearmanclient/setcontext.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

GearmanClient::setContext

Set application context

# Description

    bool GearmanClient::setContext(string $data)

Sets an arbitrary string to provide application context that can later be retrieved by GearmanClient::context.

# Parameters

`data`  
Arbitrary context data

# Return Values

Always returns `true`.

# See Also

GearmanClient::context

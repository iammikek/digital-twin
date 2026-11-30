<!-- Source: PHP Documentation, php/doc-en, reference/event/eventhttprequest/sendreplychunk.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventHttpRequest::sendReplyChunk

Send another data chunk as part of an ongoing chunked reply

# Description

    void EventHttpRequest::sendReplyChunk(EventBuffer $buf)

Send another data chunk as part of an ongoing chunked reply. After calling this method `buf` will be empty.

# Parameters

`buf`  
The data chunk to send as part of the reply.

# Return Values

# See Also

EventHttpRequest::sendReplyStart

EventHttpRequest::sendReplyEnd

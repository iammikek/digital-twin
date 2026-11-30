<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbufferevent/setwatermark.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBufferEvent::setWatermark

Adjusts read and/or write watermarks

# Description

    void EventBufferEvent::setWatermark(int $events, int $lowmark, int $highmark)

Adjusts the read watermarks, the write *watermarks*, or both, of a single buffer event.

A buffer event watermark is an edge, a value specifying number of bytes to be read or written before callback is invoked. By default every read/write event triggers a callback invocation. See [Fast portable non-blocking network programming with Libevent: Callbacks and watermarks](http://www.wangafu.net/~nickm/libevent-book/Ref6_bufferevent.html#_callbacks_and_watermarks)

# Parameters

`events`  
Bitmask of `Event::READ`, `Event::WRITE`, or both.

`lowmark`  
Minimum watermark value.

`highmark`  
Maximum watermark value. `0` means "unlimited".

# Return Values

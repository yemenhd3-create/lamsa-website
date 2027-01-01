self.addEventListener('push',e=>e.waitUntil(self.registration.showNotification('لمسة: طلب جديد',{body:'افتح لوحة المدير لرؤية الطلب.',icon:'/icon-192.png',badge:'/icon-192.png',dir:'rtl',lang:'ar',tag:'order',renotify:true})));
self.addEventListener('notificationclick',e=>{e.notification.close();e.waitUntil(clients.openWindow('/admin'))});

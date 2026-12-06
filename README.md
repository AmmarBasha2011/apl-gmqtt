# مكتبة gmqtt للغة APL

مكتبة gmqtt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gmqtt`.

## التثبيت

```
عمار مكتبة تحميل gmqtt
```

أو من داخل مشروعك:

```apl
استورد gmqtt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gmqtt`، فلازم تكون متسطبة:

```
pip install gmqtt
```

## الكلمات اللي بتضيفها

**192 عنصراً عربياً** (الدوال: 101، الثوابت: 91).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جمقت_ستوراج_بيرسيستينت_ستوراج` | `gmqtt.storage.PersistentStorage` | دالة |
| `جمقت_ستوراج_بيرسيستينت_ستوراج_احذف_ميساج_حسب_ميد` | `gmqtt.storage.PersistentStorage.remove_message_by_mid` | دالة |
| `جمقت_ستوراج_بيرسيستينت_ستوراج_امسح` | `gmqtt.storage.PersistentStorage.clear` | دالة |
| `جمقت_ستوراج_بيرسيستينت_ستوراج_انتظار_يمبتي` | `gmqtt.storage.PersistentStorage.wait_empty` | دالة |
| `جمقت_ستوراج_بيرسيستينت_ستوراج_بوش_ميساج` | `gmqtt.storage.PersistentStorage.push_message` | دالة |
| `جمقت_ستوراج_بيرسيستينت_ستوراج_جلب_كل` | `gmqtt.storage.PersistentStorage.get_all` | دالة |
| `جمقت_سوبسكريبتيون_سوبسكريبتيون` | `gmqtt.subscription.Subscription` | دالة |
| `جمقت_سوبسكريبتيون_سوبسكريبتيونس_هاندلير_ميكسين` | `gmqtt.subscription.SubscriptionsHandlerMixin` | دالة |
| `جمقت_سوبسكريبتيون_سوبسكريبتيونس_هاندلير_ميكسين_حدّث_سوبسكريبتيونس_ويث_سوبسكريبتيون_ور_توبيك` | `gmqtt.subscription.SubscriptionsHandlerMixin.update_subscriptions_with_subscription_or_topic` | دالة |
| `جمقت_سوبسكريبتيون_سوبسكريبتيونس_هاندلير_ميكسين_ريسوبسكريب` | `gmqtt.subscription.SubscriptionsHandlerMixin.resubscribe` | دالة |
| `جمقت_سوبسكريبتيون_سوبسكريبتيونس_هاندلير_ميكسين_سوبسكريب` | `gmqtt.subscription.SubscriptionsHandlerMixin.subscribe` | دالة |
| `جمقت_سوبسكريبتيون_سوبسكريبتيونس_هاندلير_ميكسين_ونسوبسكريب` | `gmqtt.subscription.SubscriptionsHandlerMixin.unsubscribe` | دالة |
| `جمقت_كلينت_كلينت` | `gmqtt.client.Client` | دالة |
| `جمقت_كلينت_كلينت_إيقاف_ريكونيكت` | `gmqtt.client.Client.stop_reconnect` | دالة |
| `جمقت_كلينت_كلينت_بوبليش` | `gmqtt.client.Client.publish` | دالة |
| `جمقت_كلينت_كلينت_جلب_سوبسكريبتيون_حسب_يدينتيفير` | `gmqtt.client.Client.get_subscription_by_identifier` | دالة |
| `جمقت_كلينت_كلينت_ديسكونيكت` | `gmqtt.client.Client.disconnect` | دالة |
| `جمقت_كلينت_كلينت_ريكونيكت` | `gmqtt.client.Client.reconnect` | دالة |
| `جمقت_كلينت_كلينت_ضبط_إعداد` | `gmqtt.client.Client.set_config` | دالة |
| `جمقت_كلينت_كلينت_ضبط_اوث_كريدينتيالس` | `gmqtt.client.Client.set_auth_credentials` | دالة |
| `جمقت_كلينت_كلينت_كونيكت` | `gmqtt.client.Client.connect` | دالة |
| `جمقت_كلينت_ميساج` | `gmqtt.client.Message` | دالة |
| `جمقت_مقت_باكاج_باكاج` | `gmqtt.mqtt.package.Package` | دالة |
| `جمقت_مقت_باكاج_باكاج_فاكتوري` | `gmqtt.mqtt.package.PackageFactory` | دالة |
| `جمقت_مقت_باكاج_باكاج_فاكتوري_بارس_باكاج` | `gmqtt.mqtt.package.PackageFactory.parse_package` | دالة |
| `جمقت_مقت_باكاج_باكاج_فاكتوري_بويلد_باكاج` | `gmqtt.mqtt.package.PackageFactory.build_package` | دالة |
| `جمقت_مقت_باكاج_بوبليش_باكيت` | `gmqtt.mqtt.package.PublishPacket` | دالة |
| `جمقت_مقت_باكاج_بوبليش_باكيت_بويلد_باكاج` | `gmqtt.mqtt.package.PublishPacket.build_package` | دالة |
| `جمقت_مقت_باكاج_ديسكونيكت_باكيت` | `gmqtt.mqtt.package.DisconnectPacket` | دالة |
| `جمقت_مقت_باكاج_ديسكونيكت_باكيت_بويلد_باكاج` | `gmqtt.mqtt.package.DisconnectPacket.build_package` | دالة |
| `جمقت_مقت_باكاج_سوبسكريب_باكيت` | `gmqtt.mqtt.package.SubscribePacket` | دالة |
| `جمقت_مقت_باكاج_سوبسكريب_باكيت_بويلد_باكاج` | `gmqtt.mqtt.package.SubscribePacket.build_package` | دالة |
| `جمقت_مقت_باكاج_سيمبل_كوماند_باكيت` | `gmqtt.mqtt.package.SimpleCommandPacket` | دالة |
| `جمقت_مقت_باكاج_سيمبل_كوماند_باكيت_بويلد_باكاج` | `gmqtt.mqtt.package.SimpleCommandPacket.build_package` | دالة |
| `جمقت_مقت_باكاج_كوماند_ويث_ميد_باكيت` | `gmqtt.mqtt.package.CommandWithMidPacket` | دالة |
| `جمقت_مقت_باكاج_كوماند_ويث_ميد_باكيت_بويلد_باكاج` | `gmqtt.mqtt.package.CommandWithMidPacket.build_package` | دالة |
| `جمقت_مقت_باكاج_لوجين_باكاج_عامل` | `gmqtt.mqtt.package.LoginPackageFactor` | دالة |
| `جمقت_مقت_باكاج_لوجين_باكاج_عامل_بويلد_باكاج` | `gmqtt.mqtt.package.LoginPackageFactor.build_package` | دالة |
| `جمقت_مقت_باكاج_ونسوبسكريب_باكيت` | `gmqtt.mqtt.package.UnsubscribePacket` | دالة |
| `جمقت_مقت_باكاج_ونسوبسكريب_باكيت_بويلد_باكاج` | `gmqtt.mqtt.package.UnsubscribePacket.build_package` | دالة |
| `جمقت_مقت_بروبيرتي_بروبيرتي` | `gmqtt.mqtt.property.Property` | دالة |
| `جمقت_مقت_بروبيرتي_بروبيرتي_دومبس` | `gmqtt.mqtt.property.Property.dumps` | دالة |
| `جمقت_مقت_بروبيرتي_بروبيرتي_فاكتوري` | `gmqtt.mqtt.property.Property.factory` | دالة |
| `جمقت_مقت_بروبيرتي_بروبيرتي_لودس` | `gmqtt.mqtt.property.Property.loads` | دالة |
| `جمقت_مقت_بروبيرتي_بروبيرتي_ونباك_هيلبير` | `gmqtt.mqtt.property.Property.unpack_helper` | دالة |
| `جمقت_مقت_بروتوكول_MQTT_بروتوكول` | `gmqtt.mqtt.protocol.MQTTProtocol` | دالة |
| `جمقت_مقت_بروتوكول_MQTT_بروتوكول_سيند_اوث_باكاج` | `gmqtt.mqtt.protocol.MQTTProtocol.send_auth_package` | دالة |
| `جمقت_مقت_بروتوكول_MQTT_بروتوكول_سيند_بوبليش` | `gmqtt.mqtt.protocol.MQTTProtocol.send_publish` | دالة |
| `جمقت_مقت_بروتوكول_MQTT_بروتوكول_سيند_بينج_ريكويست` | `gmqtt.mqtt.protocol.MQTTProtocol.send_ping_request` | دالة |
| `جمقت_مقت_بروتوكول_MQTT_بروتوكول_سيند_ديسكونيكت` | `gmqtt.mqtt.protocol.MQTTProtocol.send_disconnect` | دالة |
| `جمقت_مقت_بروتوكول_MQTT_بروتوكول_سيند_سوبسكريب_باكيت` | `gmqtt.mqtt.protocol.MQTTProtocol.send_subscribe_packet` | دالة |
| `جمقت_مقت_بروتوكول_MQTT_بروتوكول_سيند_سيمبل_كوماند_باكيت` | `gmqtt.mqtt.protocol.MQTTProtocol.send_simple_command_packet` | دالة |
| `جمقت_مقت_بروتوكول_MQTT_بروتوكول_سيند_كوماند_ويث_ميد` | `gmqtt.mqtt.protocol.MQTTProtocol.send_command_with_mid` | دالة |
| `جمقت_مقت_بروتوكول_MQTT_بروتوكول_سيند_ونسوبسكريب_باكيت` | `gmqtt.mqtt.protocol.MQTTProtocol.send_unsubscribe_packet` | دالة |
| `جمقت_مقت_بروتوكول_MQTT_بروتوكول_كونيكتيون_لوست` | `gmqtt.mqtt.protocol.MQTTProtocol.connection_lost` | دالة |
| `جمقت_مقت_بروتوكول_MQTT_بروتوكول_كونيكتيون_ماد` | `gmqtt.mqtt.protocol.MQTTProtocol.connection_made` | دالة |
| `جمقت_مقت_بروتوكول_أساس_MQTT_بروتوكول` | `gmqtt.mqtt.protocol.BaseMQTTProtocol` | دالة |
| `جمقت_مقت_بروتوكول_أساس_MQTT_بروتوكول_اقرأ` | `gmqtt.mqtt.protocol.BaseMQTTProtocol.read` | دالة |
| `جمقت_مقت_بروتوكول_أساس_MQTT_بروتوكول_اكتب_بيانات` | `gmqtt.mqtt.protocol.BaseMQTTProtocol.write_data` | دالة |
| `جمقت_مقت_بروتوكول_أساس_MQTT_بروتوكول_بيانات_ريسيفيد` | `gmqtt.mqtt.protocol.BaseMQTTProtocol.data_received` | دالة |
| `جمقت_مقت_بروتوكول_أساس_MQTT_بروتوكول_ضبط_كونيكتيون` | `gmqtt.mqtt.protocol.BaseMQTTProtocol.set_connection` | دالة |
| `جمقت_مقت_بروتوكول_أساس_MQTT_بروتوكول_كونيكتيون_لوست` | `gmqtt.mqtt.protocol.BaseMQTTProtocol.connection_lost` | دالة |
| `جمقت_مقت_بروتوكول_أساس_MQTT_بروتوكول_كونيكتيون_ماد` | `gmqtt.mqtt.protocol.BaseMQTTProtocol.connection_made` | دالة |
| `جمقت_مقت_كونستانتس_MQTT_كوماندس` | `gmqtt.mqtt.constants.MQTTCommands` | دالة |
| `جمقت_مقت_كونستانتس_بوب_اك_ريسون_كود` | `gmqtt.mqtt.constants.PubAckReasonCode` | دالة |
| `جمقت_مقت_كونستانتس_بوب_ريك_ريسون_كود` | `gmqtt.mqtt.constants.PubRecReasonCode` | دالة |
| `جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود` | `gmqtt.mqtt.constants.SubAckReasonCode` | دالة |
| `جمقت_مقت_كونستانتس_كون_اك_ريسون_كود` | `gmqtt.mqtt.constants.ConnAckReasonCode` | دالة |
| `جمقت_مقت_كونيكتيون_MQTT_كونيكتيون` | `gmqtt.mqtt.connection.MQTTConnection` | دالة |
| `جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_أغلق` | `gmqtt.mqtt.connection.MQTTConnection.close` | دالة |
| `جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_إنشاء_كونيكتيون` | `gmqtt.mqtt.connection.MQTTConnection.create_connection` | دالة |
| `جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_اوث` | `gmqtt.mqtt.connection.MQTTConnection.auth` | دالة |
| `جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_بوبليش` | `gmqtt.mqtt.connection.MQTTConnection.publish` | دالة |
| `جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_بوت_باكاج` | `gmqtt.mqtt.connection.MQTTConnection.put_package` | دالة |
| `جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_سوبسكريب` | `gmqtt.mqtt.connection.MQTTConnection.subscribe` | دالة |
| `جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_سيند_باكاج` | `gmqtt.mqtt.connection.MQTTConnection.send_package` | دالة |
| `جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_سيند_ديسكونيكت` | `gmqtt.mqtt.connection.MQTTConnection.send_disconnect` | دالة |
| `جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_سيند_سيمبل_كوماند` | `gmqtt.mqtt.connection.MQTTConnection.send_simple_command` | دالة |
| `جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_سيند_كوماند_ويث_ميد` | `gmqtt.mqtt.connection.MQTTConnection.send_command_with_mid` | دالة |
| `جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_هل_كلوسينج` | `gmqtt.mqtt.connection.MQTTConnection.is_closing` | دالة |
| `جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_ونسوبسكريب` | `gmqtt.mqtt.connection.MQTTConnection.unsubscribe` | دالة |
| `جمقت_مقت_هاندلير_MQTT_خطأ` | `gmqtt.mqtt.handler.MQTTError` | دالة |
| `جمقت_مقت_هاندلير_MQTT_كونيكت_خطأ` | `gmqtt.mqtt.handler.MQTTConnectError` | دالة |
| `جمقت_مقت_هاندلير_مقت_باكاج_هاندلير` | `gmqtt.mqtt.handler.MqttPackageHandler` | دالة |
| `جمقت_مقت_هاندلير_مقت_باكاج_هاندلير_امسح_توبيكس_الياسيس` | `gmqtt.mqtt.handler.MqttPackageHandler.clear_topics_aliases` | دالة |
| `جمقت_مقت_هاندلير_مقت_باكاج_هاندلير_بروباجات_خطأ` | `gmqtt.mqtt.handler.MqttPackageHandler.propagate_error` | دالة |
| `جمقت_مقت_هاندلير_مقت_باكاج_هاندلير_جلب_سوبسكريبتيونس_حسب_ميد` | `gmqtt.mqtt.handler.MqttPackageHandler.get_subscriptions_by_mid` | دالة |
| `جمقت_مقت_هاندلير_مقت_باكاج_هاندلير_ريسيت_خطأ_حالة` | `gmqtt.mqtt.handler.MqttPackageHandler.reset_error_state` | دالة |
| `جمقت_مقت_هاندلير_مقت_باكاج_هاندلير_ضبط_كونيكتيون` | `gmqtt.mqtt.handler.MqttPackageHandler.set_connection` | دالة |
| `جمقت_مقت_هاندلير_يفينت_رد_نداء_ميكسين` | `gmqtt.mqtt.handler.EventCallbackMixin` | دالة |
| `جمقت_مقت_هاندلير_يفينت_رد_نداء_ميكسين_إيقاف_ريكونيكت` | `gmqtt.mqtt.handler.EventCallbackMixin.stop_reconnect` | دالة |
| `جمقت_مقت_وتيلس_باك_فاريابل_بيت_ينتيجير` | `gmqtt.mqtt.utils.pack_variable_byte_integer` | دالة |
| `جمقت_مقت_وتيلس_باك_وتف_8` | `gmqtt.mqtt.utils.pack_utf8` | دالة |
| `جمقت_مقت_وتيلس_شغّل_كوراوتين_ور_فونكتيون` | `gmqtt.mqtt.utils.run_coroutine_or_function` | دالة |
| `جمقت_مقت_وتيلس_كونيكتيون_حالة` | `gmqtt.mqtt.utils.ConnectionState` | دالة |
| `جمقت_مقت_وتيلس_هل_كوراوتين_فونكتيون_ور_بارتيال` | `gmqtt.mqtt.utils.is_coroutine_function_or_partial` | دالة |
| `جمقت_مقت_وتيلس_ونباك_فاريابل_بيت_ينتيجير` | `gmqtt.mqtt.utils.unpack_variable_byte_integer` | دالة |
| `جمقت_مقت_وتيلس_ونباك_وتف_8` | `gmqtt.mqtt.utils.unpack_utf8` | دالة |
| `جمقت_مقت_وتيلس_يد_جينيراتور` | `gmqtt.mqtt.utils.IdGenerator` | دالة |
| `جمقت_مقت_وتيلس_يد_جينيراتور_التالي_يد` | `gmqtt.mqtt.utils.IdGenerator.next_id` | دالة |
| `جمقت_مقت_وتيلس_يد_جينيراتور_فري_يد` | `gmqtt.mqtt.utils.IdGenerator.free_id` | دالة |
| `جمقت_كلينت_ونليميتيد_ريكونيكتس` | `gmqtt.client.UNLIMITED_RECONNECTS` | ثابت |
| `جمقت_مقت_باكاج_LAST_MID` | `gmqtt.mqtt.package.LAST_MID` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_ERR_ACL_دينيد` | `gmqtt.mqtt.constants.MQTT_ERR_ACL_DENIED` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_ERR_AGAIN` | `gmqtt.mqtt.constants.MQTT_ERR_AGAIN` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_ERR_AUTH` | `gmqtt.mqtt.constants.MQTT_ERR_AUTH` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_ERR_CONN_LOST` | `gmqtt.mqtt.constants.MQTT_ERR_CONN_LOST` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_ERR_CONN_ريفوسيد` | `gmqtt.mqtt.constants.MQTT_ERR_CONN_REFUSED` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_ERR_ERRNO` | `gmqtt.mqtt.constants.MQTT_ERR_ERRNO` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_ERR_INVAL` | `gmqtt.mqtt.constants.MQTT_ERR_INVAL` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_ERR_NOMEM` | `gmqtt.mqtt.constants.MQTT_ERR_NOMEM` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_ERR_NOT_FOUND` | `gmqtt.mqtt.constants.MQTT_ERR_NOT_FOUND` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_ERR_NOT_سوبورتيد` | `gmqtt.mqtt.constants.MQTT_ERR_NOT_SUPPORTED` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_ERR_NO_CONN` | `gmqtt.mqtt.constants.MQTT_ERR_NO_CONN` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_ERR_QUEUE_SIZE` | `gmqtt.mqtt.constants.MQTT_ERR_QUEUE_SIZE` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_ERR_TLS` | `gmqtt.mqtt.constants.MQTT_ERR_TLS` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_ERR_بروتوكول` | `gmqtt.mqtt.constants.MQTT_ERR_PROTOCOL` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_ERR_بيلود_SIZE` | `gmqtt.mqtt.constants.MQTT_ERR_PAYLOAD_SIZE` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_ERR_سوكسيس` | `gmqtt.mqtt.constants.MQTT_ERR_SUCCESS` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_ERR_ونكنون` | `gmqtt.mqtt.constants.MQTT_ERR_UNKNOWN` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_كوماندس_بوباك` | `gmqtt.mqtt.constants.MQTTCommands.PUBACK` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_كوماندس_بوبريك` | `gmqtt.mqtt.constants.MQTTCommands.PUBREC` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_كوماندس_بوبريل` | `gmqtt.mqtt.constants.MQTTCommands.PUBREL` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_كوماندس_بوبكومب` | `gmqtt.mqtt.constants.MQTTCommands.PUBCOMP` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_كوماندس_بوبليش` | `gmqtt.mqtt.constants.MQTTCommands.PUBLISH` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_كوماندس_بينجريسب` | `gmqtt.mqtt.constants.MQTTCommands.PINGRESP` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_كوماندس_بينجريق` | `gmqtt.mqtt.constants.MQTTCommands.PINGREQ` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_كوماندس_ديسكونيكت` | `gmqtt.mqtt.constants.MQTTCommands.DISCONNECT` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_كوماندس_سوباك` | `gmqtt.mqtt.constants.MQTTCommands.SUBACK` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_كوماندس_سوبسكريب` | `gmqtt.mqtt.constants.MQTTCommands.SUBSCRIBE` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_كوماندس_كوناك` | `gmqtt.mqtt.constants.MQTTCommands.CONNACK` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_كوماندس_كونيكت` | `gmqtt.mqtt.constants.MQTTCommands.CONNECT` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_كوماندس_ونسوباك` | `gmqtt.mqtt.constants.MQTTCommands.UNSUBACK` | ثابت |
| `جمقت_مقت_كونستانتس_MQTT_كوماندس_ونسوبسكريب` | `gmqtt.mqtt.constants.MQTTCommands.UNSUBSCRIBE` | ثابت |
| `جمقت_مقت_كونستانتس_بوب_اك_ريسون_كود_NOT_اوثوريزيد` | `gmqtt.mqtt.constants.PubAckReasonCode.NOT_AUTHORIZED` | ثابت |
| `جمقت_مقت_كونستانتس_بوب_اك_ريسون_كود_NO_ماتشينج_سوبسكريبيرس` | `gmqtt.mqtt.constants.PubAckReasonCode.NO_MATCHING_SUBSCRIBERS` | ثابت |
| `جمقت_مقت_كونستانتس_بوب_اك_ريسون_كود_QUOTA_يكسيديد` | `gmqtt.mqtt.constants.PubAckReasonCode.QUOTA_EXCEEDED` | ثابت |
| `جمقت_مقت_كونستانتس_بوب_اك_ريسون_كود_TOPIC_NAME_ينفاليد` | `gmqtt.mqtt.constants.PubAckReasonCode.TOPIC_NAME_INVALID` | ثابت |
| `جمقت_مقت_كونستانتس_بوب_اك_ريسون_كود_باكيت_يدينتيفير_IN_USE` | `gmqtt.mqtt.constants.PubAckReasonCode.PACKET_IDENTIFIER_IN_USE` | ثابت |
| `جمقت_مقت_كونستانتس_بوب_اك_ريسون_كود_بيلود_فورمات_ينفاليد` | `gmqtt.mqtt.constants.PubAckReasonCode.PAYLOAD_FORMAT_INVALID` | ثابت |
| `جمقت_مقت_كونستانتس_بوب_اك_ريسون_كود_سوكسيس` | `gmqtt.mqtt.constants.PubAckReasonCode.SUCCESS` | ثابت |
| `جمقت_مقت_كونستانتس_بوب_اك_ريسون_كود_ونسبيسيفيد_ERROR` | `gmqtt.mqtt.constants.PubAckReasonCode.UNSPECIFIED_ERROR` | ثابت |
| `جمقت_مقت_كونستانتس_بوب_اك_ريسون_كود_يمبليمينتاتيون_سبيسيفيك_ERROR` | `gmqtt.mqtt.constants.PubAckReasonCode.IMPLEMENTATION_SPECIFIC_ERROR` | ثابت |
| `جمقت_مقت_كونستانتس_بوب_ريك_ريسون_كود_NOT_اوثوريزيد` | `gmqtt.mqtt.constants.PubRecReasonCode.NOT_AUTHORIZED` | ثابت |
| `جمقت_مقت_كونستانتس_بوب_ريك_ريسون_كود_NO_ماتشينج_سوبسكريبيرس` | `gmqtt.mqtt.constants.PubRecReasonCode.NO_MATCHING_SUBSCRIBERS` | ثابت |
| `جمقت_مقت_كونستانتس_بوب_ريك_ريسون_كود_QUOTA_يكسيديد` | `gmqtt.mqtt.constants.PubRecReasonCode.QUOTA_EXCEEDED` | ثابت |
| `جمقت_مقت_كونستانتس_بوب_ريك_ريسون_كود_TOPIC_NAME_ينفاليد` | `gmqtt.mqtt.constants.PubRecReasonCode.TOPIC_NAME_INVALID` | ثابت |
| `جمقت_مقت_كونستانتس_بوب_ريك_ريسون_كود_باكيت_يدينتيفير_IN_USE` | `gmqtt.mqtt.constants.PubRecReasonCode.PACKET_IDENTIFIER_IN_USE` | ثابت |
| `جمقت_مقت_كونستانتس_بوب_ريك_ريسون_كود_بيلود_فورمات_ينفاليد` | `gmqtt.mqtt.constants.PubRecReasonCode.PAYLOAD_FORMAT_INVALID` | ثابت |
| `جمقت_مقت_كونستانتس_بوب_ريك_ريسون_كود_سوكسيس` | `gmqtt.mqtt.constants.PubRecReasonCode.SUCCESS` | ثابت |
| `جمقت_مقت_كونستانتس_بوب_ريك_ريسون_كود_ونسبيسيفيد_ERROR` | `gmqtt.mqtt.constants.PubRecReasonCode.UNSPECIFIED_ERROR` | ثابت |
| `جمقت_مقت_كونستانتس_بوب_ريك_ريسون_كود_يمبليمينتاتيون_سبيسيفيك_ERROR` | `gmqtt.mqtt.constants.PubRecReasonCode.IMPLEMENTATION_SPECIFIC_ERROR` | ثابت |
| `جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_NOT_اوثوريزيد` | `gmqtt.mqtt.constants.SubAckReasonCode.NOT_AUTHORIZED` | ثابت |
| `جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_QOS0` | `gmqtt.mqtt.constants.SubAckReasonCode.QOS0` | ثابت |
| `جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_QOS1` | `gmqtt.mqtt.constants.SubAckReasonCode.QOS1` | ثابت |
| `جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_QOS2` | `gmqtt.mqtt.constants.SubAckReasonCode.QOS2` | ثابت |
| `جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_QUOTA_يكسيديد` | `gmqtt.mqtt.constants.SubAckReasonCode.QUOTA_EXCEEDED` | ثابت |
| `جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_TOPIC_صفّي_ينفاليد` | `gmqtt.mqtt.constants.SubAckReasonCode.TOPIC_FILTER_INVALID` | ثابت |
| `جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_باكيت_يدينتيفير_IN_USE` | `gmqtt.mqtt.constants.SubAckReasonCode.PACKET_IDENTIFIER_IN_USE` | ثابت |
| `جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_سوبسكريبتيون_يدينتيفيرس_NOT_سوبورتيد` | `gmqtt.mqtt.constants.SubAckReasonCode.SUBSCRIPTION_IDENTIFIERS_NOT_SUPPORTED` | ثابت |
| `جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_شاريد_سوبسكريبتيونس_NOT_سوبورتيد` | `gmqtt.mqtt.constants.SubAckReasonCode.SHARED_SUBSCRIPTIONS_NOT_SUPPORTED` | ثابت |
| `جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_ونسبيسيفيد_ERROR` | `gmqtt.mqtt.constants.SubAckReasonCode.UNSPECIFIED_ERROR` | ثابت |
| `جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_ويلدكارد_سوبسكريبتيونس_NOT_سوبورتيد` | `gmqtt.mqtt.constants.SubAckReasonCode.WILDCARD_SUBSCRIPTIONS_NOT_SUPPORTED` | ثابت |
| `جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_يمبليمينتاتيون_سبيسيفيك_ERROR` | `gmqtt.mqtt.constants.SubAckReasonCode.IMPLEMENTATION_SPECIFIC_ERROR` | ثابت |
| `جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_BAD_اوثينتيكاتيون_ميثود` | `gmqtt.mqtt.constants.ConnAckReasonCode.BAD_AUTHENTICATION_METHOD` | ثابت |
| `جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_BAD_وسيرنام_OR_باسورد` | `gmqtt.mqtt.constants.ConnAckReasonCode.BAD_USERNAME_OR_PASSWORD` | ثابت |
| `جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_NOT_اوثوريزيد` | `gmqtt.mqtt.constants.ConnAckReasonCode.NOT_AUTHORIZED` | ثابت |
| `جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_QOS_NOT_سوبورتيد` | `gmqtt.mqtt.constants.ConnAckReasonCode.QOS_NOT_SUPPORTED` | ثابت |
| `جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_TOPIC_NAME_ينفاليد` | `gmqtt.mqtt.constants.ConnAckReasonCode.TOPIC_NAME_INVALID` | ثابت |
| `جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_USE_انوثير_سيرفير` | `gmqtt.mqtt.constants.ConnAckReasonCode.USE_ANOTHER_SERVER` | ثابت |
| `جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_باكيت_TOO_LARGE` | `gmqtt.mqtt.constants.ConnAckReasonCode.PACKET_TOO_LARGE` | ثابت |
| `جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_بانيد` | `gmqtt.mqtt.constants.ConnAckReasonCode.BANNED` | ثابت |
| `جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_بروتوكول_ERROR` | `gmqtt.mqtt.constants.ConnAckReasonCode.PROTOCOL_ERROR` | ثابت |
| `جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_بيلود_فورمات_ينفاليد` | `gmqtt.mqtt.constants.ConnAckReasonCode.PAYLOAD_FORMAT_INVALID` | ثابت |
| `جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_ريتين_NOT_سوبورتيد` | `gmqtt.mqtt.constants.ConnAckReasonCode.RETAIN_NOT_SUPPORTED` | ثابت |
| `جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_سوكسيس` | `gmqtt.mqtt.constants.ConnAckReasonCode.SUCCESS` | ثابت |
| `جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_سيرفير_BUSY` | `gmqtt.mqtt.constants.ConnAckReasonCode.SERVER_BUSY` | ثابت |
| `جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_سيرفير_MOVED` | `gmqtt.mqtt.constants.ConnAckReasonCode.SERVER_MOVED` | ثابت |
| `جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_سيرفير_ونافيلابل` | `gmqtt.mqtt.constants.ConnAckReasonCode.SERVER_UNAVAILABLE` | ثابت |
| `جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_كلينت_يدينتيفير_NOT_VALID` | `gmqtt.mqtt.constants.ConnAckReasonCode.CLIENT_IDENTIFIER_NOT_VALID` | ثابت |
| `جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_كونيكتيون_RATE_يكسيديد` | `gmqtt.mqtt.constants.ConnAckReasonCode.CONNECTION_RATE_EXCEEDED` | ثابت |
| `جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_مالفورميد_باكيت` | `gmqtt.mqtt.constants.ConnAckReasonCode.MALFORMED_PACKET` | ثابت |
| `جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_ونسبيسيفيد_ERROR` | `gmqtt.mqtt.constants.ConnAckReasonCode.UNSPECIFIED_ERROR` | ثابت |
| `جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_ونسوبورتيد_بروتوكول_فيرسيون` | `gmqtt.mqtt.constants.ConnAckReasonCode.UNSUPPORTED_PROTOCOL_VERSION` | ثابت |
| `جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_يمبليمينتاتيون_سبيسيفيك_ERROR` | `gmqtt.mqtt.constants.ConnAckReasonCode.IMPLEMENTATION_SPECIFIC_ERROR` | ثابت |
| `جمقت_مقت_كونستانتس_كوناك_اكسيبتيد` | `gmqtt.mqtt.constants.CONNACK_ACCEPTED` | ثابت |
| `جمقت_مقت_كونستانتس_كوناك_ريفوسيد_BAD_وسيرنام_باسورد` | `gmqtt.mqtt.constants.CONNACK_REFUSED_BAD_USERNAME_PASSWORD` | ثابت |
| `جمقت_مقت_كونستانتس_كوناك_ريفوسيد_NOT_اوثوريزيد` | `gmqtt.mqtt.constants.CONNACK_REFUSED_NOT_AUTHORIZED` | ثابت |
| `جمقت_مقت_كونستانتس_كوناك_ريفوسيد_بروتوكول_فيرسيون` | `gmqtt.mqtt.constants.CONNACK_REFUSED_PROTOCOL_VERSION` | ثابت |
| `جمقت_مقت_كونستانتس_كوناك_ريفوسيد_سيرفير_ونافيلابل` | `gmqtt.mqtt.constants.CONNACK_REFUSED_SERVER_UNAVAILABLE` | ثابت |
| `جمقت_مقت_كونستانتس_كوناك_ريفوسيد_يدينتيفير_ريجيكتيد` | `gmqtt.mqtt.constants.CONNACK_REFUSED_IDENTIFIER_REJECTED` | ثابت |
| `جمقت_مقت_كونستانتس_ونليميتيد_ريكونيكتس` | `gmqtt.mqtt.constants.UNLIMITED_RECONNECTS` | ثابت |

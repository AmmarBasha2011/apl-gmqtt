"""مولّد تلقائياً — مكتبة gmqtt لـ APL.

مكتبة gmqtt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gmqtt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GMQTT_FUNCS = {
    "جمقت_ستوراج_بيرسيستينت_ستوراج": "gmqtt.storage.PersistentStorage",
    "جمقت_ستوراج_بيرسيستينت_ستوراج_احذف_ميساج_حسب_ميد": "gmqtt.storage.PersistentStorage.remove_message_by_mid",
    "جمقت_ستوراج_بيرسيستينت_ستوراج_امسح": "gmqtt.storage.PersistentStorage.clear",
    "جمقت_ستوراج_بيرسيستينت_ستوراج_انتظار_يمبتي": "gmqtt.storage.PersistentStorage.wait_empty",
    "جمقت_ستوراج_بيرسيستينت_ستوراج_بوش_ميساج": "gmqtt.storage.PersistentStorage.push_message",
    "جمقت_ستوراج_بيرسيستينت_ستوراج_جلب_كل": "gmqtt.storage.PersistentStorage.get_all",
    "جمقت_سوبسكريبتيون_سوبسكريبتيون": "gmqtt.subscription.Subscription",
    "جمقت_سوبسكريبتيون_سوبسكريبتيونس_هاندلير_ميكسين": "gmqtt.subscription.SubscriptionsHandlerMixin",
    "جمقت_سوبسكريبتيون_سوبسكريبتيونس_هاندلير_ميكسين_حدّث_سوبسكريبتيونس_ويث_سوبسكريبتيون_ور_توبيك": "gmqtt.subscription.SubscriptionsHandlerMixin.update_subscriptions_with_subscription_or_topic",
    "جمقت_سوبسكريبتيون_سوبسكريبتيونس_هاندلير_ميكسين_ريسوبسكريب": "gmqtt.subscription.SubscriptionsHandlerMixin.resubscribe",
    "جمقت_سوبسكريبتيون_سوبسكريبتيونس_هاندلير_ميكسين_سوبسكريب": "gmqtt.subscription.SubscriptionsHandlerMixin.subscribe",
    "جمقت_سوبسكريبتيون_سوبسكريبتيونس_هاندلير_ميكسين_ونسوبسكريب": "gmqtt.subscription.SubscriptionsHandlerMixin.unsubscribe",
    "جمقت_كلينت_كلينت": "gmqtt.client.Client",
    "جمقت_كلينت_كلينت_إيقاف_ريكونيكت": "gmqtt.client.Client.stop_reconnect",
    "جمقت_كلينت_كلينت_بوبليش": "gmqtt.client.Client.publish",
    "جمقت_كلينت_كلينت_جلب_سوبسكريبتيون_حسب_يدينتيفير": "gmqtt.client.Client.get_subscription_by_identifier",
    "جمقت_كلينت_كلينت_ديسكونيكت": "gmqtt.client.Client.disconnect",
    "جمقت_كلينت_كلينت_ريكونيكت": "gmqtt.client.Client.reconnect",
    "جمقت_كلينت_كلينت_ضبط_إعداد": "gmqtt.client.Client.set_config",
    "جمقت_كلينت_كلينت_ضبط_اوث_كريدينتيالس": "gmqtt.client.Client.set_auth_credentials",
    "جمقت_كلينت_كلينت_كونيكت": "gmqtt.client.Client.connect",
    "جمقت_كلينت_ميساج": "gmqtt.client.Message",
    "جمقت_مقت_باكاج_باكاج": "gmqtt.mqtt.package.Package",
    "جمقت_مقت_باكاج_باكاج_فاكتوري": "gmqtt.mqtt.package.PackageFactory",
    "جمقت_مقت_باكاج_باكاج_فاكتوري_بارس_باكاج": "gmqtt.mqtt.package.PackageFactory.parse_package",
    "جمقت_مقت_باكاج_باكاج_فاكتوري_بويلد_باكاج": "gmqtt.mqtt.package.PackageFactory.build_package",
    "جمقت_مقت_باكاج_بوبليش_باكيت": "gmqtt.mqtt.package.PublishPacket",
    "جمقت_مقت_باكاج_بوبليش_باكيت_بويلد_باكاج": "gmqtt.mqtt.package.PublishPacket.build_package",
    "جمقت_مقت_باكاج_ديسكونيكت_باكيت": "gmqtt.mqtt.package.DisconnectPacket",
    "جمقت_مقت_باكاج_ديسكونيكت_باكيت_بويلد_باكاج": "gmqtt.mqtt.package.DisconnectPacket.build_package",
    "جمقت_مقت_باكاج_سوبسكريب_باكيت": "gmqtt.mqtt.package.SubscribePacket",
    "جمقت_مقت_باكاج_سوبسكريب_باكيت_بويلد_باكاج": "gmqtt.mqtt.package.SubscribePacket.build_package",
    "جمقت_مقت_باكاج_سيمبل_كوماند_باكيت": "gmqtt.mqtt.package.SimpleCommandPacket",
    "جمقت_مقت_باكاج_سيمبل_كوماند_باكيت_بويلد_باكاج": "gmqtt.mqtt.package.SimpleCommandPacket.build_package",
    "جمقت_مقت_باكاج_كوماند_ويث_ميد_باكيت": "gmqtt.mqtt.package.CommandWithMidPacket",
    "جمقت_مقت_باكاج_كوماند_ويث_ميد_باكيت_بويلد_باكاج": "gmqtt.mqtt.package.CommandWithMidPacket.build_package",
    "جمقت_مقت_باكاج_لوجين_باكاج_عامل": "gmqtt.mqtt.package.LoginPackageFactor",
    "جمقت_مقت_باكاج_لوجين_باكاج_عامل_بويلد_باكاج": "gmqtt.mqtt.package.LoginPackageFactor.build_package",
    "جمقت_مقت_باكاج_ونسوبسكريب_باكيت": "gmqtt.mqtt.package.UnsubscribePacket",
    "جمقت_مقت_باكاج_ونسوبسكريب_باكيت_بويلد_باكاج": "gmqtt.mqtt.package.UnsubscribePacket.build_package",
    "جمقت_مقت_بروبيرتي_بروبيرتي": "gmqtt.mqtt.property.Property",
    "جمقت_مقت_بروبيرتي_بروبيرتي_دومبس": "gmqtt.mqtt.property.Property.dumps",
    "جمقت_مقت_بروبيرتي_بروبيرتي_فاكتوري": "gmqtt.mqtt.property.Property.factory",
    "جمقت_مقت_بروبيرتي_بروبيرتي_لودس": "gmqtt.mqtt.property.Property.loads",
    "جمقت_مقت_بروبيرتي_بروبيرتي_ونباك_هيلبير": "gmqtt.mqtt.property.Property.unpack_helper",
    "جمقت_مقت_بروتوكول_MQTT_بروتوكول": "gmqtt.mqtt.protocol.MQTTProtocol",
    "جمقت_مقت_بروتوكول_MQTT_بروتوكول_سيند_اوث_باكاج": "gmqtt.mqtt.protocol.MQTTProtocol.send_auth_package",
    "جمقت_مقت_بروتوكول_MQTT_بروتوكول_سيند_بوبليش": "gmqtt.mqtt.protocol.MQTTProtocol.send_publish",
    "جمقت_مقت_بروتوكول_MQTT_بروتوكول_سيند_بينج_ريكويست": "gmqtt.mqtt.protocol.MQTTProtocol.send_ping_request",
    "جمقت_مقت_بروتوكول_MQTT_بروتوكول_سيند_ديسكونيكت": "gmqtt.mqtt.protocol.MQTTProtocol.send_disconnect",
    "جمقت_مقت_بروتوكول_MQTT_بروتوكول_سيند_سوبسكريب_باكيت": "gmqtt.mqtt.protocol.MQTTProtocol.send_subscribe_packet",
    "جمقت_مقت_بروتوكول_MQTT_بروتوكول_سيند_سيمبل_كوماند_باكيت": "gmqtt.mqtt.protocol.MQTTProtocol.send_simple_command_packet",
    "جمقت_مقت_بروتوكول_MQTT_بروتوكول_سيند_كوماند_ويث_ميد": "gmqtt.mqtt.protocol.MQTTProtocol.send_command_with_mid",
    "جمقت_مقت_بروتوكول_MQTT_بروتوكول_سيند_ونسوبسكريب_باكيت": "gmqtt.mqtt.protocol.MQTTProtocol.send_unsubscribe_packet",
    "جمقت_مقت_بروتوكول_MQTT_بروتوكول_كونيكتيون_لوست": "gmqtt.mqtt.protocol.MQTTProtocol.connection_lost",
    "جمقت_مقت_بروتوكول_MQTT_بروتوكول_كونيكتيون_ماد": "gmqtt.mqtt.protocol.MQTTProtocol.connection_made",
    "جمقت_مقت_بروتوكول_أساس_MQTT_بروتوكول": "gmqtt.mqtt.protocol.BaseMQTTProtocol",
    "جمقت_مقت_بروتوكول_أساس_MQTT_بروتوكول_اقرأ": "gmqtt.mqtt.protocol.BaseMQTTProtocol.read",
    "جمقت_مقت_بروتوكول_أساس_MQTT_بروتوكول_اكتب_بيانات": "gmqtt.mqtt.protocol.BaseMQTTProtocol.write_data",
    "جمقت_مقت_بروتوكول_أساس_MQTT_بروتوكول_بيانات_ريسيفيد": "gmqtt.mqtt.protocol.BaseMQTTProtocol.data_received",
    "جمقت_مقت_بروتوكول_أساس_MQTT_بروتوكول_ضبط_كونيكتيون": "gmqtt.mqtt.protocol.BaseMQTTProtocol.set_connection",
    "جمقت_مقت_بروتوكول_أساس_MQTT_بروتوكول_كونيكتيون_لوست": "gmqtt.mqtt.protocol.BaseMQTTProtocol.connection_lost",
    "جمقت_مقت_بروتوكول_أساس_MQTT_بروتوكول_كونيكتيون_ماد": "gmqtt.mqtt.protocol.BaseMQTTProtocol.connection_made",
    "جمقت_مقت_كونستانتس_MQTT_كوماندس": "gmqtt.mqtt.constants.MQTTCommands",
    "جمقت_مقت_كونستانتس_بوب_اك_ريسون_كود": "gmqtt.mqtt.constants.PubAckReasonCode",
    "جمقت_مقت_كونستانتس_بوب_ريك_ريسون_كود": "gmqtt.mqtt.constants.PubRecReasonCode",
    "جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود": "gmqtt.mqtt.constants.SubAckReasonCode",
    "جمقت_مقت_كونستانتس_كون_اك_ريسون_كود": "gmqtt.mqtt.constants.ConnAckReasonCode",
    "جمقت_مقت_كونيكتيون_MQTT_كونيكتيون": "gmqtt.mqtt.connection.MQTTConnection",
    "جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_أغلق": "gmqtt.mqtt.connection.MQTTConnection.close",
    "جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_إنشاء_كونيكتيون": "gmqtt.mqtt.connection.MQTTConnection.create_connection",
    "جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_اوث": "gmqtt.mqtt.connection.MQTTConnection.auth",
    "جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_بوبليش": "gmqtt.mqtt.connection.MQTTConnection.publish",
    "جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_بوت_باكاج": "gmqtt.mqtt.connection.MQTTConnection.put_package",
    "جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_سوبسكريب": "gmqtt.mqtt.connection.MQTTConnection.subscribe",
    "جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_سيند_باكاج": "gmqtt.mqtt.connection.MQTTConnection.send_package",
    "جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_سيند_ديسكونيكت": "gmqtt.mqtt.connection.MQTTConnection.send_disconnect",
    "جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_سيند_سيمبل_كوماند": "gmqtt.mqtt.connection.MQTTConnection.send_simple_command",
    "جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_سيند_كوماند_ويث_ميد": "gmqtt.mqtt.connection.MQTTConnection.send_command_with_mid",
    "جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_هل_كلوسينج": "gmqtt.mqtt.connection.MQTTConnection.is_closing",
    "جمقت_مقت_كونيكتيون_MQTT_كونيكتيون_ونسوبسكريب": "gmqtt.mqtt.connection.MQTTConnection.unsubscribe",
    "جمقت_مقت_هاندلير_MQTT_خطأ": "gmqtt.mqtt.handler.MQTTError",
    "جمقت_مقت_هاندلير_MQTT_كونيكت_خطأ": "gmqtt.mqtt.handler.MQTTConnectError",
    "جمقت_مقت_هاندلير_مقت_باكاج_هاندلير": "gmqtt.mqtt.handler.MqttPackageHandler",
    "جمقت_مقت_هاندلير_مقت_باكاج_هاندلير_امسح_توبيكس_الياسيس": "gmqtt.mqtt.handler.MqttPackageHandler.clear_topics_aliases",
    "جمقت_مقت_هاندلير_مقت_باكاج_هاندلير_بروباجات_خطأ": "gmqtt.mqtt.handler.MqttPackageHandler.propagate_error",
    "جمقت_مقت_هاندلير_مقت_باكاج_هاندلير_جلب_سوبسكريبتيونس_حسب_ميد": "gmqtt.mqtt.handler.MqttPackageHandler.get_subscriptions_by_mid",
    "جمقت_مقت_هاندلير_مقت_باكاج_هاندلير_ريسيت_خطأ_حالة": "gmqtt.mqtt.handler.MqttPackageHandler.reset_error_state",
    "جمقت_مقت_هاندلير_مقت_باكاج_هاندلير_ضبط_كونيكتيون": "gmqtt.mqtt.handler.MqttPackageHandler.set_connection",
    "جمقت_مقت_هاندلير_يفينت_رد_نداء_ميكسين": "gmqtt.mqtt.handler.EventCallbackMixin",
    "جمقت_مقت_هاندلير_يفينت_رد_نداء_ميكسين_إيقاف_ريكونيكت": "gmqtt.mqtt.handler.EventCallbackMixin.stop_reconnect",
    "جمقت_مقت_وتيلس_باك_فاريابل_بيت_ينتيجير": "gmqtt.mqtt.utils.pack_variable_byte_integer",
    "جمقت_مقت_وتيلس_باك_وتف_8": "gmqtt.mqtt.utils.pack_utf8",
    "جمقت_مقت_وتيلس_شغّل_كوراوتين_ور_فونكتيون": "gmqtt.mqtt.utils.run_coroutine_or_function",
    "جمقت_مقت_وتيلس_كونيكتيون_حالة": "gmqtt.mqtt.utils.ConnectionState",
    "جمقت_مقت_وتيلس_هل_كوراوتين_فونكتيون_ور_بارتيال": "gmqtt.mqtt.utils.is_coroutine_function_or_partial",
    "جمقت_مقت_وتيلس_ونباك_فاريابل_بيت_ينتيجير": "gmqtt.mqtt.utils.unpack_variable_byte_integer",
    "جمقت_مقت_وتيلس_ونباك_وتف_8": "gmqtt.mqtt.utils.unpack_utf8",
    "جمقت_مقت_وتيلس_يد_جينيراتور": "gmqtt.mqtt.utils.IdGenerator",
    "جمقت_مقت_وتيلس_يد_جينيراتور_التالي_يد": "gmqtt.mqtt.utils.IdGenerator.next_id",
    "جمقت_مقت_وتيلس_يد_جينيراتور_فري_يد": "gmqtt.mqtt.utils.IdGenerator.free_id",
}

GMQTT_CONSTS = {
    "جمقت_كلينت_ونليميتيد_ريكونيكتس": "gmqtt.client.UNLIMITED_RECONNECTS",
    "جمقت_مقت_باكاج_LAST_MID": "gmqtt.mqtt.package.LAST_MID",
    "جمقت_مقت_كونستانتس_MQTT_ERR_ACL_دينيد": "gmqtt.mqtt.constants.MQTT_ERR_ACL_DENIED",
    "جمقت_مقت_كونستانتس_MQTT_ERR_AGAIN": "gmqtt.mqtt.constants.MQTT_ERR_AGAIN",
    "جمقت_مقت_كونستانتس_MQTT_ERR_AUTH": "gmqtt.mqtt.constants.MQTT_ERR_AUTH",
    "جمقت_مقت_كونستانتس_MQTT_ERR_CONN_LOST": "gmqtt.mqtt.constants.MQTT_ERR_CONN_LOST",
    "جمقت_مقت_كونستانتس_MQTT_ERR_CONN_ريفوسيد": "gmqtt.mqtt.constants.MQTT_ERR_CONN_REFUSED",
    "جمقت_مقت_كونستانتس_MQTT_ERR_ERRNO": "gmqtt.mqtt.constants.MQTT_ERR_ERRNO",
    "جمقت_مقت_كونستانتس_MQTT_ERR_INVAL": "gmqtt.mqtt.constants.MQTT_ERR_INVAL",
    "جمقت_مقت_كونستانتس_MQTT_ERR_NOMEM": "gmqtt.mqtt.constants.MQTT_ERR_NOMEM",
    "جمقت_مقت_كونستانتس_MQTT_ERR_NOT_FOUND": "gmqtt.mqtt.constants.MQTT_ERR_NOT_FOUND",
    "جمقت_مقت_كونستانتس_MQTT_ERR_NOT_سوبورتيد": "gmqtt.mqtt.constants.MQTT_ERR_NOT_SUPPORTED",
    "جمقت_مقت_كونستانتس_MQTT_ERR_NO_CONN": "gmqtt.mqtt.constants.MQTT_ERR_NO_CONN",
    "جمقت_مقت_كونستانتس_MQTT_ERR_QUEUE_SIZE": "gmqtt.mqtt.constants.MQTT_ERR_QUEUE_SIZE",
    "جمقت_مقت_كونستانتس_MQTT_ERR_TLS": "gmqtt.mqtt.constants.MQTT_ERR_TLS",
    "جمقت_مقت_كونستانتس_MQTT_ERR_بروتوكول": "gmqtt.mqtt.constants.MQTT_ERR_PROTOCOL",
    "جمقت_مقت_كونستانتس_MQTT_ERR_بيلود_SIZE": "gmqtt.mqtt.constants.MQTT_ERR_PAYLOAD_SIZE",
    "جمقت_مقت_كونستانتس_MQTT_ERR_سوكسيس": "gmqtt.mqtt.constants.MQTT_ERR_SUCCESS",
    "جمقت_مقت_كونستانتس_MQTT_ERR_ونكنون": "gmqtt.mqtt.constants.MQTT_ERR_UNKNOWN",
    "جمقت_مقت_كونستانتس_MQTT_كوماندس_بوباك": "gmqtt.mqtt.constants.MQTTCommands.PUBACK",
    "جمقت_مقت_كونستانتس_MQTT_كوماندس_بوبريك": "gmqtt.mqtt.constants.MQTTCommands.PUBREC",
    "جمقت_مقت_كونستانتس_MQTT_كوماندس_بوبريل": "gmqtt.mqtt.constants.MQTTCommands.PUBREL",
    "جمقت_مقت_كونستانتس_MQTT_كوماندس_بوبكومب": "gmqtt.mqtt.constants.MQTTCommands.PUBCOMP",
    "جمقت_مقت_كونستانتس_MQTT_كوماندس_بوبليش": "gmqtt.mqtt.constants.MQTTCommands.PUBLISH",
    "جمقت_مقت_كونستانتس_MQTT_كوماندس_بينجريسب": "gmqtt.mqtt.constants.MQTTCommands.PINGRESP",
    "جمقت_مقت_كونستانتس_MQTT_كوماندس_بينجريق": "gmqtt.mqtt.constants.MQTTCommands.PINGREQ",
    "جمقت_مقت_كونستانتس_MQTT_كوماندس_ديسكونيكت": "gmqtt.mqtt.constants.MQTTCommands.DISCONNECT",
    "جمقت_مقت_كونستانتس_MQTT_كوماندس_سوباك": "gmqtt.mqtt.constants.MQTTCommands.SUBACK",
    "جمقت_مقت_كونستانتس_MQTT_كوماندس_سوبسكريب": "gmqtt.mqtt.constants.MQTTCommands.SUBSCRIBE",
    "جمقت_مقت_كونستانتس_MQTT_كوماندس_كوناك": "gmqtt.mqtt.constants.MQTTCommands.CONNACK",
    "جمقت_مقت_كونستانتس_MQTT_كوماندس_كونيكت": "gmqtt.mqtt.constants.MQTTCommands.CONNECT",
    "جمقت_مقت_كونستانتس_MQTT_كوماندس_ونسوباك": "gmqtt.mqtt.constants.MQTTCommands.UNSUBACK",
    "جمقت_مقت_كونستانتس_MQTT_كوماندس_ونسوبسكريب": "gmqtt.mqtt.constants.MQTTCommands.UNSUBSCRIBE",
    "جمقت_مقت_كونستانتس_بوب_اك_ريسون_كود_NOT_اوثوريزيد": "gmqtt.mqtt.constants.PubAckReasonCode.NOT_AUTHORIZED",
    "جمقت_مقت_كونستانتس_بوب_اك_ريسون_كود_NO_ماتشينج_سوبسكريبيرس": "gmqtt.mqtt.constants.PubAckReasonCode.NO_MATCHING_SUBSCRIBERS",
    "جمقت_مقت_كونستانتس_بوب_اك_ريسون_كود_QUOTA_يكسيديد": "gmqtt.mqtt.constants.PubAckReasonCode.QUOTA_EXCEEDED",
    "جمقت_مقت_كونستانتس_بوب_اك_ريسون_كود_TOPIC_NAME_ينفاليد": "gmqtt.mqtt.constants.PubAckReasonCode.TOPIC_NAME_INVALID",
    "جمقت_مقت_كونستانتس_بوب_اك_ريسون_كود_باكيت_يدينتيفير_IN_USE": "gmqtt.mqtt.constants.PubAckReasonCode.PACKET_IDENTIFIER_IN_USE",
    "جمقت_مقت_كونستانتس_بوب_اك_ريسون_كود_بيلود_فورمات_ينفاليد": "gmqtt.mqtt.constants.PubAckReasonCode.PAYLOAD_FORMAT_INVALID",
    "جمقت_مقت_كونستانتس_بوب_اك_ريسون_كود_سوكسيس": "gmqtt.mqtt.constants.PubAckReasonCode.SUCCESS",
    "جمقت_مقت_كونستانتس_بوب_اك_ريسون_كود_ونسبيسيفيد_ERROR": "gmqtt.mqtt.constants.PubAckReasonCode.UNSPECIFIED_ERROR",
    "جمقت_مقت_كونستانتس_بوب_اك_ريسون_كود_يمبليمينتاتيون_سبيسيفيك_ERROR": "gmqtt.mqtt.constants.PubAckReasonCode.IMPLEMENTATION_SPECIFIC_ERROR",
    "جمقت_مقت_كونستانتس_بوب_ريك_ريسون_كود_NOT_اوثوريزيد": "gmqtt.mqtt.constants.PubRecReasonCode.NOT_AUTHORIZED",
    "جمقت_مقت_كونستانتس_بوب_ريك_ريسون_كود_NO_ماتشينج_سوبسكريبيرس": "gmqtt.mqtt.constants.PubRecReasonCode.NO_MATCHING_SUBSCRIBERS",
    "جمقت_مقت_كونستانتس_بوب_ريك_ريسون_كود_QUOTA_يكسيديد": "gmqtt.mqtt.constants.PubRecReasonCode.QUOTA_EXCEEDED",
    "جمقت_مقت_كونستانتس_بوب_ريك_ريسون_كود_TOPIC_NAME_ينفاليد": "gmqtt.mqtt.constants.PubRecReasonCode.TOPIC_NAME_INVALID",
    "جمقت_مقت_كونستانتس_بوب_ريك_ريسون_كود_باكيت_يدينتيفير_IN_USE": "gmqtt.mqtt.constants.PubRecReasonCode.PACKET_IDENTIFIER_IN_USE",
    "جمقت_مقت_كونستانتس_بوب_ريك_ريسون_كود_بيلود_فورمات_ينفاليد": "gmqtt.mqtt.constants.PubRecReasonCode.PAYLOAD_FORMAT_INVALID",
    "جمقت_مقت_كونستانتس_بوب_ريك_ريسون_كود_سوكسيس": "gmqtt.mqtt.constants.PubRecReasonCode.SUCCESS",
    "جمقت_مقت_كونستانتس_بوب_ريك_ريسون_كود_ونسبيسيفيد_ERROR": "gmqtt.mqtt.constants.PubRecReasonCode.UNSPECIFIED_ERROR",
    "جمقت_مقت_كونستانتس_بوب_ريك_ريسون_كود_يمبليمينتاتيون_سبيسيفيك_ERROR": "gmqtt.mqtt.constants.PubRecReasonCode.IMPLEMENTATION_SPECIFIC_ERROR",
    "جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_NOT_اوثوريزيد": "gmqtt.mqtt.constants.SubAckReasonCode.NOT_AUTHORIZED",
    "جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_QOS0": "gmqtt.mqtt.constants.SubAckReasonCode.QOS0",
    "جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_QOS1": "gmqtt.mqtt.constants.SubAckReasonCode.QOS1",
    "جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_QOS2": "gmqtt.mqtt.constants.SubAckReasonCode.QOS2",
    "جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_QUOTA_يكسيديد": "gmqtt.mqtt.constants.SubAckReasonCode.QUOTA_EXCEEDED",
    "جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_TOPIC_صفّي_ينفاليد": "gmqtt.mqtt.constants.SubAckReasonCode.TOPIC_FILTER_INVALID",
    "جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_باكيت_يدينتيفير_IN_USE": "gmqtt.mqtt.constants.SubAckReasonCode.PACKET_IDENTIFIER_IN_USE",
    "جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_سوبسكريبتيون_يدينتيفيرس_NOT_سوبورتيد": "gmqtt.mqtt.constants.SubAckReasonCode.SUBSCRIPTION_IDENTIFIERS_NOT_SUPPORTED",
    "جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_شاريد_سوبسكريبتيونس_NOT_سوبورتيد": "gmqtt.mqtt.constants.SubAckReasonCode.SHARED_SUBSCRIPTIONS_NOT_SUPPORTED",
    "جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_ونسبيسيفيد_ERROR": "gmqtt.mqtt.constants.SubAckReasonCode.UNSPECIFIED_ERROR",
    "جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_ويلدكارد_سوبسكريبتيونس_NOT_سوبورتيد": "gmqtt.mqtt.constants.SubAckReasonCode.WILDCARD_SUBSCRIPTIONS_NOT_SUPPORTED",
    "جمقت_مقت_كونستانتس_سوب_اك_ريسون_كود_يمبليمينتاتيون_سبيسيفيك_ERROR": "gmqtt.mqtt.constants.SubAckReasonCode.IMPLEMENTATION_SPECIFIC_ERROR",
    "جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_BAD_اوثينتيكاتيون_ميثود": "gmqtt.mqtt.constants.ConnAckReasonCode.BAD_AUTHENTICATION_METHOD",
    "جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_BAD_وسيرنام_OR_باسورد": "gmqtt.mqtt.constants.ConnAckReasonCode.BAD_USERNAME_OR_PASSWORD",
    "جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_NOT_اوثوريزيد": "gmqtt.mqtt.constants.ConnAckReasonCode.NOT_AUTHORIZED",
    "جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_QOS_NOT_سوبورتيد": "gmqtt.mqtt.constants.ConnAckReasonCode.QOS_NOT_SUPPORTED",
    "جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_TOPIC_NAME_ينفاليد": "gmqtt.mqtt.constants.ConnAckReasonCode.TOPIC_NAME_INVALID",
    "جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_USE_انوثير_سيرفير": "gmqtt.mqtt.constants.ConnAckReasonCode.USE_ANOTHER_SERVER",
    "جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_باكيت_TOO_LARGE": "gmqtt.mqtt.constants.ConnAckReasonCode.PACKET_TOO_LARGE",
    "جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_بانيد": "gmqtt.mqtt.constants.ConnAckReasonCode.BANNED",
    "جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_بروتوكول_ERROR": "gmqtt.mqtt.constants.ConnAckReasonCode.PROTOCOL_ERROR",
    "جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_بيلود_فورمات_ينفاليد": "gmqtt.mqtt.constants.ConnAckReasonCode.PAYLOAD_FORMAT_INVALID",
    "جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_ريتين_NOT_سوبورتيد": "gmqtt.mqtt.constants.ConnAckReasonCode.RETAIN_NOT_SUPPORTED",
    "جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_سوكسيس": "gmqtt.mqtt.constants.ConnAckReasonCode.SUCCESS",
    "جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_سيرفير_BUSY": "gmqtt.mqtt.constants.ConnAckReasonCode.SERVER_BUSY",
    "جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_سيرفير_MOVED": "gmqtt.mqtt.constants.ConnAckReasonCode.SERVER_MOVED",
    "جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_سيرفير_ونافيلابل": "gmqtt.mqtt.constants.ConnAckReasonCode.SERVER_UNAVAILABLE",
    "جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_كلينت_يدينتيفير_NOT_VALID": "gmqtt.mqtt.constants.ConnAckReasonCode.CLIENT_IDENTIFIER_NOT_VALID",
    "جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_كونيكتيون_RATE_يكسيديد": "gmqtt.mqtt.constants.ConnAckReasonCode.CONNECTION_RATE_EXCEEDED",
    "جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_مالفورميد_باكيت": "gmqtt.mqtt.constants.ConnAckReasonCode.MALFORMED_PACKET",
    "جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_ونسبيسيفيد_ERROR": "gmqtt.mqtt.constants.ConnAckReasonCode.UNSPECIFIED_ERROR",
    "جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_ونسوبورتيد_بروتوكول_فيرسيون": "gmqtt.mqtt.constants.ConnAckReasonCode.UNSUPPORTED_PROTOCOL_VERSION",
    "جمقت_مقت_كونستانتس_كون_اك_ريسون_كود_يمبليمينتاتيون_سبيسيفيك_ERROR": "gmqtt.mqtt.constants.ConnAckReasonCode.IMPLEMENTATION_SPECIFIC_ERROR",
    "جمقت_مقت_كونستانتس_كوناك_اكسيبتيد": "gmqtt.mqtt.constants.CONNACK_ACCEPTED",
    "جمقت_مقت_كونستانتس_كوناك_ريفوسيد_BAD_وسيرنام_باسورد": "gmqtt.mqtt.constants.CONNACK_REFUSED_BAD_USERNAME_PASSWORD",
    "جمقت_مقت_كونستانتس_كوناك_ريفوسيد_NOT_اوثوريزيد": "gmqtt.mqtt.constants.CONNACK_REFUSED_NOT_AUTHORIZED",
    "جمقت_مقت_كونستانتس_كوناك_ريفوسيد_بروتوكول_فيرسيون": "gmqtt.mqtt.constants.CONNACK_REFUSED_PROTOCOL_VERSION",
    "جمقت_مقت_كونستانتس_كوناك_ريفوسيد_سيرفير_ونافيلابل": "gmqtt.mqtt.constants.CONNACK_REFUSED_SERVER_UNAVAILABLE",
    "جمقت_مقت_كونستانتس_كوناك_ريفوسيد_يدينتيفير_ريجيكتيد": "gmqtt.mqtt.constants.CONNACK_REFUSED_IDENTIFIER_REJECTED",
    "جمقت_مقت_كونستانتس_ونليميتيد_ريكونيكتس": "gmqtt.mqtt.constants.UNLIMITED_RECONNECTS",
}

IMPORT_MODULES = ['gmqtt', 'gmqtt.client', 'gmqtt.mqtt.connection', 'gmqtt.mqtt.constants', 'gmqtt.mqtt.handler', 'gmqtt.mqtt.package', 'gmqtt.mqtt.property', 'gmqtt.mqtt.protocol', 'gmqtt.mqtt.utils', 'gmqtt.storage', 'gmqtt.subscription']
IMPORT_CHECK = r"(?<![\w.])(?:gmqtt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GMQTT_HELP = [
    "# gmqtt - مكتبة gmqtt للغة APL",
]

_GMQTT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gmqtt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GMQTT_CONSTS:
        return GMQTT_CONSTS[word]
    if word in GMQTT_FUNCS:
        return GMQTT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GMQTT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GMQTT_TOKEN.sub(_gmqtt_replace, text)

import 'dart:convert';
import 'dart:io';

import 'package:file_picker/file_picker.dart';
import 'package:http/http.dart' as http;

class ManualDetectionService {
  final String baseUrl;

  ManualDetectionService({
    this.baseUrl = 'http://10.0.2.2:8000', // Android emulator ke liye
    // agar physical device same Wi‑Fi pe hai:
    // baseUrl = 'http://<PC-IP>:8000'
  });

  Future<Map<String, dynamic>?> pickAndDetectAudio(String userId) async {
    // 1) Audio file pick
    final result = await FilePicker.platform.pickFiles(
      type: FileType.custom,
      allowedExtensions: ['wav', 'mp3', 'm4a'],
    );

    if (result == null || result.files.single.path == null) {
      return null; // user ne cancel kar diya
    }

    final filePath = result.files.single.path!;
    final file = File(filePath);

    // 2) Multipart request
    final uri = Uri.parse('$baseUrl/manual/detect');
    final request = http.MultipartRequest('POST', uri);

    request.fields['user_id'] = userId;
    request.files.add(
      await http.MultipartFile.fromPath(
        'file',
        file.path,
      ),
    );

    // 3) Send
    final streamed = await request.send();
    final response = await http.Response.fromStream(streamed);

    if (response.statusCode == 200) {
      return jsonDecode(response.body) as Map<String, dynamic>;
    } else {
      throw Exception(
          'Manual detect failed: ${response.statusCode} ${response.body}');
    }
  }
}

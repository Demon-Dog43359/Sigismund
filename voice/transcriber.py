from faster_whisper import WhisperModel

model = WhisperModel('base', device='cpu', compute_type='int8')

def transcribe(audio_file):
    segments, info = model.transcribe(audio_file)

    text=""
    for segment in segments:
        text += segment.text

    return text

if __name__ == "__main__":
    result = transcribe('test_audio.wav')
    print(result)
